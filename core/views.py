"""
Core Views
Main application views.
"""
from datetime import date

from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.views.generic import TemplateView

from apps.auth.mixins import RoleRequiredMixin
from apps.auth.models import User
from apps.finance.models import AccountingDonor, AccountingPledge, AccountingProject, Account
from apps.global_setup.models import Branch, Department
from apps.membership.models import Member, MemberBranch


class ModuleIndexView(RoleRequiredMixin, TemplateView):
    module_title = ""
    required_roles = []

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.module_title:
            context["title"] = self.module_title
        return context


class FinanceIndexView(ModuleIndexView):
    template_name = "finance/index.html"
    module_title = "Finance"
    required_roles = ["Administrator", "Pastor/Leader", "Finance Team"]


class DashboardView(ModuleIndexView):
    template_name = "dashboard/index.html"
    module_title = "Dashboard"
    required_roles = [
        "Administrator",
        "Pastor/Leader",
        "Finance Team",
        "Secretary/Clerk",
        "Department Leader",
        "Member",
    ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        total_pledges = AccountingPledge.objects.aggregate(total=Sum("pledge_amount"))["total"] or 0
        total_collected = AccountingPledge.objects.aggregate(total=Sum("paid_amount"))["total"] or 0
        total_members = Member.objects.count()

        male_members = Member.objects.filter(gender__iexact="male").count()
        female_members = Member.objects.filter(gender__iexact="female").count()
        other_members = max(total_members - male_members - female_members, 0)

        active_branch_memberships = MemberBranch.objects.filter(end_date__isnull=True)
        members_by_branch = list(
            active_branch_memberships.values("branch__name_lang1", "branch_ref")
            .annotate(total=Count("member", distinct=True))
            .order_by("-total")[:8]
        )

        monthly_pledges_qs = (
            AccountingPledge.objects.exclude(pledge_date__isnull=True)
            .annotate(month=TruncMonth("pledge_date"))
            .values("month")
            .annotate(pledged=Sum("pledge_amount"), collected=Sum("paid_amount"))
            .order_by("-month")[:8]
        )
        monthly_pledges = list(reversed(list(monthly_pledges_qs)))

        age_bands = {
            "Under 18": 0,
            "18-30": 0,
            "31-45": 0,
            "46-60": 0,
            "60+": 0,
        }
        today = date.today()
        for dob in Member.objects.exclude(date_of_birth__isnull=True).values_list("date_of_birth", flat=True):
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            if age < 18:
                age_bands["Under 18"] += 1
            elif age <= 30:
                age_bands["18-30"] += 1
            elif age <= 45:
                age_bands["31-45"] += 1
            elif age <= 60:
                age_bands["46-60"] += 1
            else:
                age_bands["60+"] += 1

        open_projects = AccountingProject.objects.filter(is_open=True).count()
        closed_projects = AccountingProject.objects.filter(is_open=False).count()
        project_rows = []
        for project in AccountingProject.objects.select_related("branch").annotate(
            pledged_total=Sum("accountingpledge__pledge_amount"),
            collected_total=Sum("accountingpledge__paid_amount"),
        ).order_by("-created_at", "-id")[:6]:
            pledged_total = project.pledged_total or 0
            collected_total = project.collected_total or 0
            progress = round((collected_total / pledged_total) * 100, 1) if pledged_total else 0
            project_rows.append(
                {
                    "name": project.project_name or project.project_code or "Unnamed project",
                    "branch": project.branch.name_lang1 if project.branch else project.branch_ref,
                    "pledged": pledged_total,
                    "collected": collected_total,
                    "progress": min(progress, 100),
                    "is_open": project.is_open,
                }
            )

        total_project_target = AccountingProject.objects.aggregate(total=Sum("target_amount"))["total"] or 0
        total_project_collected = AccountingProject.objects.aggregate(total=Sum("total_collected"))["total"] or 0
        project_target_progress = (
            round((total_project_collected / total_project_target) * 100, 1) if total_project_target else 0
        )

        context.update(
            {
                "total_members": total_members,
                "total_users": User.objects.count(),
                "total_branches": Branch.objects.count(),
                "total_departments": Department.objects.count(),
                "open_projects": open_projects,
                "total_donors": AccountingDonor.objects.count(),
                "total_accounts": Account.objects.count(),
                "total_pledges": total_pledges,
                "total_collected": total_collected,
                "collection_rate": round((total_collected / total_pledges) * 100, 1) if total_pledges else 0,
                "female_members": female_members,
                "male_members": male_members,
                "other_members": other_members,
                "closed_projects": closed_projects,
                "project_target_progress": project_target_progress,
                "project_target_total": total_project_target,
                "project_collected_total": total_project_collected,
                "branch_distribution_labels": [
                    row["branch__name_lang1"] or row["branch_ref"] or "Unknown Branch" for row in members_by_branch
                ],
                "branch_distribution_data": [row["total"] for row in members_by_branch],
                "monthly_pledge_labels": [
                    row["month"].strftime("%b %Y") for row in monthly_pledges if row.get("month")
                ],
                "monthly_pledged_data": [round(row.get("pledged") or 0, 2) for row in monthly_pledges],
                "monthly_collected_data": [round(row.get("collected") or 0, 2) for row in monthly_pledges],
                "gender_labels": ["Male", "Female", "Other"],
                "gender_data": [male_members, female_members, other_members],
                "age_band_labels": list(age_bands.keys()),
                "age_band_data": list(age_bands.values()),
                "project_status_data": [open_projects, closed_projects],
                "project_rows": project_rows,
                "recent_members": Member.objects.order_by("-id")[:5],
                "recent_projects": AccountingProject.objects.select_related("branch").order_by("-created_at", "-id")[:5],
            }
        )
        return context


class AssetIndexView(ModuleIndexView):
    template_name = "asset/index.html"
    module_title = "Assets"
    required_roles = ["Administrator", "Pastor/Leader", "Secretary/Clerk"]


class GlobalSetupIndexView(ModuleIndexView):
    template_name = "global_setup/index.html"
    module_title = "Global Setup"
    required_roles = ["Administrator", "Pastor/Leader"]
