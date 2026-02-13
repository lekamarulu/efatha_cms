"""
Membership Views
Django class-based views for membership management
"""
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.views import View
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.db.models import Q, Sum
from django.db import transaction
from datetime import date
from django.shortcuts import render

from apps.auth.mixins import RoleRequiredMixin
from apps.global_setup.models import Branchcell
from .models import (
    Member,
    MemberBranch,
    MemberBranchChurchPosition,
    MemberBranchDepartmentLeadership,
    MemberBranchMinistry,
    MemberEducation,
    MemberOccupation,
    AttendanceService,
    AttendanceRecord,
)
from .forms import (
    MemberForm,
    MemberBranchForm,
    MemberEducationForm,
    MemberOccupationForm,
    AttendanceServiceForm,
    AttendanceRecordForm,
)


class MembershipAccessMixin(RoleRequiredMixin):
    required_roles = ["Administrator", "Pastor/Leader", "Secretary/Clerk", "Department Leader", "Finance Team"]


class BranchCellOptionsView(MembershipAccessMixin, View):
    def get(self, request, *args, **kwargs):
        branch_id = request.GET.get("branch")
        selected_cell = request.GET.get("branch_cell")
        branch_cells = Branchcell.objects.none()
        if branch_id:
            branch_cells = Branchcell.objects.filter(branch_id=branch_id).order_by("name_lang1", "cell_id")
        return render(
            request,
            "membership/partials/branch_cell_options.html",
            {"branch_cells": branch_cells, "selected_cell": selected_cell},
        )


class MembershipIndexView(MembershipAccessMixin, TemplateView):
    """Membership module index/dashboard."""
    template_name = 'membership/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Membership Management')
        context['total_members'] = Member.objects.count()
        context['active_branches'] = MemberBranch.objects.filter(end_date__isnull=True).count()
        context['male_members'] = Member.objects.filter(gender__iexact='male').count()
        context['female_members'] = Member.objects.filter(gender__iexact='female').count()
        context['recent_members'] = Member.objects.order_by('-id')[:5]
        context['attendance_services'] = AttendanceService.objects.count()
        context['attendance_records'] = AttendanceRecord.objects.count()
        totals = AttendanceService.objects.aggregate(
            total_children_male=Sum("children_male_count"),
            total_children_female=Sum("children_female_count"),
            total_adults_male=Sum("adults_male_count"),
            total_adults_female=Sum("adults_female_count"),
            total_saved_male=Sum("saved_male_count"),
            total_saved_female=Sum("saved_female_count"),
        )
        context["total_service_attendance"] = (
            (totals["total_children_male"] or 0)
            + (totals["total_children_female"] or 0)
            + (totals["total_adults_male"] or 0)
            + (totals["total_adults_female"] or 0)
        )
        context["total_saved_in_services"] = (totals["total_saved_male"] or 0) + (totals["total_saved_female"] or 0)
        return context


class MemberListView(MembershipAccessMixin, ListView):
    """List all members."""
    model = Member
    template_name = 'membership/member_list.html'
    context_object_name = 'members'
    paginate_by = 20
    ordering = ['-id']

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(member_ref__icontains=search_query) |
                Q(full_name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(phone_number__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Members')
        context['search_query'] = self.request.GET.get('search', '')
        return context


class MemberDetailView(MembershipAccessMixin, DetailView):
    """Display member details."""
    model = Member
    template_name = 'membership/member_detail.html'
    context_object_name = 'member'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Member Details')
        context['branches'] = MemberBranch.objects.filter(member=self.object)
        context['educations'] = MemberEducation.objects.filter(member=self.object)
        context['occupations'] = MemberOccupation.objects.filter(member=self.object)
        context['positions'] = MemberBranchChurchPosition.objects.filter(member=self.object)
        context['ministries'] = MemberBranchMinistry.objects.filter(member=self.object)
        return context


class MemberCreateView(MembershipAccessMixin, CreateView):
    """Create a new member."""
    model = Member
    form_class = MemberForm
    template_name = 'membership/member_form.html'
    success_url = reverse_lazy('membership:member-list')

    def form_valid(self, form):
        branch = form.cleaned_data["branch"]
        branch_cell = form.cleaned_data["branch_cell"]
        with transaction.atomic():
            self.object = form.save()
            MemberBranch.objects.create(
                member=self.object,
                member_ref=self.object.member_ref,
                branch=branch,
                branch_ref=branch.branch_ref,
                start_date=date.today(),
                church_cell=branch_cell.cell_id,
            )
        messages.success(self.request, _('Member created successfully.'))
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Create Member')
        context['action'] = _('Create')
        return context


class MemberUpdateView(MembershipAccessMixin, UpdateView):
    """Update member details."""
    model = Member
    form_class = MemberForm
    template_name = 'membership/member_form.html'
    success_url = reverse_lazy('membership:member-list')

    def form_valid(self, form):
        branch = form.cleaned_data.get("branch")
        branch_cell = form.cleaned_data.get("branch_cell")
        with transaction.atomic():
            response = super().form_valid(form)
            if branch and branch_cell:
                assignment = (
                    MemberBranch.objects.filter(member=self.object)
                    .order_by("end_date", "-start_date", "-id")
                    .first()
                )
                if assignment:
                    assignment.branch = branch
                    assignment.branch_ref = branch.branch_ref
                    assignment.church_cell = branch_cell.cell_id
                    assignment.member_ref = self.object.member_ref
                    assignment.save()
                else:
                    MemberBranch.objects.create(
                        member=self.object,
                        member_ref=self.object.member_ref,
                        branch=branch,
                        branch_ref=branch.branch_ref,
                        start_date=date.today(),
                        church_cell=branch_cell.cell_id,
                    )
        messages.success(self.request, _('Member updated successfully.'))
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Edit Member')
        context['action'] = _('Update')
        return context


class MemberDeleteView(MembershipAccessMixin, DeleteView):
    """Delete a member."""
    model = Member
    template_name = 'membership/member_confirm_delete.html'
    success_url = reverse_lazy('membership:member-list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, _('Member deleted successfully.'))
        return super().delete(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Delete Member')
        return context


# Member Branch Views
class MemberBranchCreateView(MembershipAccessMixin, CreateView):
    """Assign member to a branch."""
    model = MemberBranch
    form_class = MemberBranchForm
    template_name = 'membership/member_branch_form.html'

    def get_initial(self):
        initial = super().get_initial()
        member = Member.objects.get(pk=self.kwargs["member_id"])
        initial["member"] = member
        initial["member_ref"] = member.member_ref
        return initial

    def form_valid(self, form):
        member = Member.objects.get(pk=self.kwargs["member_id"])
        form.instance.member = member
        form.instance.member_ref = member.member_ref
        form.instance.branch_ref = form.instance.branch.branch_ref
        messages.success(self.request, _('Member branch assignment created successfully.'))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('membership:member-detail', kwargs={'pk': self.object.member.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Assign Member to Branch')
        return context


# Member Education Views
class MemberEducationCreateView(MembershipAccessMixin, CreateView):
    """Add member education."""
    model = MemberEducation
    form_class = MemberEducationForm
    template_name = 'membership/member_education_form.html'

    def get_initial(self):
        initial = super().get_initial()
        member = Member.objects.get(pk=self.kwargs["member_id"])
        initial["member"] = member
        initial["member_ref"] = member.member_ref
        return initial

    def form_valid(self, form):
        member = Member.objects.get(pk=self.kwargs["member_id"])
        form.instance.member = member
        form.instance.member_ref = member.member_ref
        if form.instance.education_level:
            form.instance.level_ref = form.instance.education_level.level_ref
        if form.instance.institution:
            form.instance.institution_ref = form.instance.institution.institution_ref
        messages.success(self.request, _('Member education added successfully.'))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('membership:member-detail', kwargs={'pk': self.object.member.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Add Member Education')
        return context


# Member Occupation Views
class MemberOccupationCreateView(MembershipAccessMixin, CreateView):
    """Add member occupation."""
    model = MemberOccupation
    form_class = MemberOccupationForm
    template_name = 'membership/member_occupation_form.html'

    def get_initial(self):
        initial = super().get_initial()
        member = Member.objects.get(pk=self.kwargs["member_id"])
        initial["member"] = member
        initial["member_ref"] = member.member_ref
        return initial

    def form_valid(self, form):
        member = Member.objects.get(pk=self.kwargs["member_id"])
        form.instance.member = member
        form.instance.member_ref = member.member_ref
        messages.success(self.request, _('Member occupation added successfully.'))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('membership:member-detail', kwargs={'pk': self.object.member.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = _('Add Member Occupation')
        return context


class AttendanceServiceListView(MembershipAccessMixin, ListView):
    model = AttendanceService
    template_name = "membership/attendance_service_list.html"
    context_object_name = "services"
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset().select_related("branch")
        search_query = self.request.GET.get("search", "")
        if search_query:
            queryset = queryset.filter(
                Q(service_type__icontains=search_query)
                | Q(preacher_name__icontains=search_query)
                | Q(branch__name_lang1__icontains=search_query)
                | Q(branch_ref__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Service Attendance")
        context["search_query"] = self.request.GET.get("search", "")
        return context


class AttendanceServiceCreateView(MembershipAccessMixin, CreateView):
    model = AttendanceService
    form_class = AttendanceServiceForm
    template_name = "membership/attendance_service_form.html"
    success_url = reverse_lazy("membership:attendance-service-list")

    def form_valid(self, form):
        messages.success(self.request, _("Attendance service created successfully."))
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Create Service")
        context["action"] = _("Create")
        return context


class AttendanceServiceUpdateView(MembershipAccessMixin, UpdateView):
    model = AttendanceService
    form_class = AttendanceServiceForm
    template_name = "membership/attendance_service_form.html"

    def form_valid(self, form):
        messages.success(self.request, _("Attendance service updated successfully."))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("membership:attendance-service-detail", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Edit Service")
        context["action"] = _("Update")
        return context


class AttendanceServiceDetailView(MembershipAccessMixin, DetailView):
    model = AttendanceService
    template_name = "membership/attendance_service_detail.html"
    context_object_name = "service"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        records = AttendanceRecord.objects.filter(service=self.object).select_related("member")
        context["title"] = _("Service Attendance Details")
        context["records"] = records
        context["present_count"] = records.filter(status="PRESENT").count()
        context["absent_count"] = records.filter(status="ABSENT").count()
        context["late_count"] = records.filter(status="LATE").count()
        context["excused_count"] = records.filter(status="EXCUSED").count()
        context["total_children"] = self.object.total_children
        context["total_adults"] = self.object.total_adults
        context["total_attendance"] = self.object.total_attendance
        return context


class AttendanceRecordCreateView(MembershipAccessMixin, CreateView):
    model = AttendanceRecord
    form_class = AttendanceRecordForm
    template_name = "membership/attendance_record_form.html"

    def dispatch(self, request, *args, **kwargs):
        self.service = AttendanceService.objects.get(pk=self.kwargs["service_id"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.service = self.service
        form.instance.member_ref = form.instance.member.member_ref
        messages.success(self.request, _("Attendance recorded successfully."))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("membership:attendance-service-detail", kwargs={"pk": self.service.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Record Attendance")
        context["action"] = _("Record")
        context["service"] = self.service
        return context


class AttendanceRecordUpdateView(MembershipAccessMixin, UpdateView):
    model = AttendanceRecord
    form_class = AttendanceRecordForm
    template_name = "membership/attendance_record_form.html"

    def form_valid(self, form):
        form.instance.member_ref = form.instance.member.member_ref
        messages.success(self.request, _("Attendance updated successfully."))
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("membership:attendance-service-detail", kwargs={"pk": self.object.service.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Edit Attendance")
        context["action"] = _("Update")
        context["service"] = self.object.service
        return context


class AttendanceRecordDeleteView(MembershipAccessMixin, DeleteView):
    model = AttendanceRecord
    template_name = "membership/attendance_record_confirm_delete.html"

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, _("Attendance record deleted successfully."))
        return super().delete(request, *args, **kwargs)

    def get_success_url(self):
        return reverse("membership:attendance-service-detail", kwargs={"pk": self.object.service.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Delete Attendance Record")
        return context
