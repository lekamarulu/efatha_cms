from django.contrib import messages
from django.db.models import Sum
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from apps.auth.mixins import RoleRequiredMixin
from .forms import AccountingDonorForm, AccountingPledgeForm, AccountingProjectForm
from .models import (
    Account,
    AccountingDonor,
    AccountingPledge,
    AccountingProject,
    AccountJournalHeader,
    FinancialYear,
)


class FinanceAccessMixin(RoleRequiredMixin):
    required_roles = ["Administrator", "Pastor/Leader", "Finance Team"]


class FinanceIndexView(FinanceAccessMixin, TemplateView):
    template_name = "finance/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        total_pledged = AccountingPledge.objects.aggregate(total=Sum("pledge_amount"))["total"] or 0
        total_paid = AccountingPledge.objects.aggregate(total=Sum("paid_amount"))["total"] or 0
        context.update(
            {
                "title": "Finance",
                "total_accounts": Account.objects.count(),
                "total_donors": AccountingDonor.objects.count(),
                "active_projects": AccountingProject.objects.filter(is_open=True).count(),
                "total_pledged": total_pledged,
                "total_paid": total_paid,
                "collection_rate": round((total_paid / total_pledged) * 100, 1) if total_pledged else 0,
                "current_fin_year": FinancialYear.objects.filter(is_current=True).first(),
                "recent_pledges": AccountingPledge.objects.select_related("project", "donor").order_by("-created_at", "-id")[:6],
            }
        )
        return context


class AccountListView(FinanceAccessMixin, ListView):
    template_name = "finance/account_list.html"
    model = Account
    context_object_name = "accounts"
    paginate_by = 25
    ordering = ["account_code"]


class DonorListView(FinanceAccessMixin, ListView):
    template_name = "finance/donor_list.html"
    model = AccountingDonor
    context_object_name = "donors"
    paginate_by = 20
    ordering = ["full_name"]


class DonorCreateView(FinanceAccessMixin, CreateView):
    template_name = "finance/donor_form.html"
    model = AccountingDonor
    form_class = AccountingDonorForm
    success_url = reverse_lazy("finance:donor-list")

    def form_valid(self, form):
        messages.success(self.request, "Donor created successfully.")
        return super().form_valid(form)


class DonorUpdateView(FinanceAccessMixin, UpdateView):
    template_name = "finance/donor_form.html"
    model = AccountingDonor
    form_class = AccountingDonorForm
    success_url = reverse_lazy("finance:donor-list")

    def form_valid(self, form):
        messages.success(self.request, "Donor updated successfully.")
        return super().form_valid(form)


class DonorDeleteView(FinanceAccessMixin, DeleteView):
    template_name = "finance/donor_confirm_delete.html"
    model = AccountingDonor
    success_url = reverse_lazy("finance:donor-list")


class ProjectListView(FinanceAccessMixin, ListView):
    template_name = "finance/project_list.html"
    model = AccountingProject
    context_object_name = "projects"
    paginate_by = 20
    ordering = ["-is_open", "project_name"]


class ProjectCreateView(FinanceAccessMixin, CreateView):
    template_name = "finance/project_form.html"
    model = AccountingProject
    form_class = AccountingProjectForm
    success_url = reverse_lazy("finance:project-list")

    def form_valid(self, form):
        if form.cleaned_data.get("branch"):
            form.instance.branch_ref = form.cleaned_data["branch"].branch_ref
        messages.success(self.request, "Project created successfully.")
        return super().form_valid(form)


class ProjectUpdateView(FinanceAccessMixin, UpdateView):
    template_name = "finance/project_form.html"
    model = AccountingProject
    form_class = AccountingProjectForm
    success_url = reverse_lazy("finance:project-list")

    def form_valid(self, form):
        if form.cleaned_data.get("branch"):
            form.instance.branch_ref = form.cleaned_data["branch"].branch_ref
        messages.success(self.request, "Project updated successfully.")
        return super().form_valid(form)


class ProjectDeleteView(FinanceAccessMixin, DeleteView):
    template_name = "finance/project_confirm_delete.html"
    model = AccountingProject
    success_url = reverse_lazy("finance:project-list")


class PledgeListView(FinanceAccessMixin, ListView):
    template_name = "finance/pledge_list.html"
    model = AccountingPledge
    context_object_name = "pledges"
    paginate_by = 20
    ordering = ["-pledge_date", "-id"]


class PledgeCreateView(FinanceAccessMixin, CreateView):
    template_name = "finance/pledge_form.html"
    model = AccountingPledge
    form_class = AccountingPledgeForm
    success_url = reverse_lazy("finance:pledge-list")

    def form_valid(self, form):
        branch = form.cleaned_data.get("branch")
        if branch:
            form.instance.branch_ref = branch.branch_ref
        messages.success(self.request, "Pledge created successfully.")
        return super().form_valid(form)


class PledgeUpdateView(FinanceAccessMixin, UpdateView):
    template_name = "finance/pledge_form.html"
    model = AccountingPledge
    form_class = AccountingPledgeForm
    success_url = reverse_lazy("finance:pledge-list")

    def form_valid(self, form):
        branch = form.cleaned_data.get("branch")
        if branch:
            form.instance.branch_ref = branch.branch_ref
        messages.success(self.request, "Pledge updated successfully.")
        return super().form_valid(form)


class PledgeDeleteView(FinanceAccessMixin, DeleteView):
    template_name = "finance/pledge_confirm_delete.html"
    model = AccountingPledge
    success_url = reverse_lazy("finance:pledge-list")


class JournalListView(FinanceAccessMixin, ListView):
    template_name = "finance/journal_list.html"
    model = AccountJournalHeader
    context_object_name = "journals"
    paginate_by = 25
    ordering = ["-journal_date", "-id"]
