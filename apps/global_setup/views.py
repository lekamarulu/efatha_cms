from django.contrib import messages
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView

from apps.auth.mixins import RoleRequiredMixin
from .forms import BranchForm, CurrencyForm, DefaultInfoForm, DepartmentForm, MinistryForm, PositionForm, RegionForm
from .models import Branch, Currency, DefaultInfo, Department, Ministry, Position, Region


class SettingsAccessMixin(RoleRequiredMixin):
    required_roles = ["Administrator", "Pastor/Leader"]


class SettingsManageMixin(RoleRequiredMixin):
    required_role = "Administrator"


class SettingsIndexView(SettingsAccessMixin, TemplateView):
    template_name = "global_setup/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "title": "Settings",
                "total_regions": Region.objects.count(),
                "total_branches": Branch.objects.count(),
                "total_departments": Department.objects.count(),
                "total_ministries": Ministry.objects.count(),
                "total_positions": Position.objects.count(),
                "total_currencies": Currency.objects.count(),
                "default_info": DefaultInfo.objects.order_by("-id").first(),
            }
        )
        return context


class RegionListView(SettingsAccessMixin, ListView):
    model = Region
    template_name = "global_setup/region_list.html"
    context_object_name = "regions"
    ordering = ["region_ref"]


class RegionCreateView(SettingsManageMixin, CreateView):
    model = Region
    template_name = "global_setup/region_form.html"
    form_class = RegionForm
    success_url = reverse_lazy("global_setup:region-list")

    def form_valid(self, form):
        messages.success(self.request, "Region created successfully.")
        return super().form_valid(form)


class RegionUpdateView(SettingsManageMixin, UpdateView):
    model = Region
    template_name = "global_setup/region_form.html"
    form_class = RegionForm
    success_url = reverse_lazy("global_setup:region-list")

    def form_valid(self, form):
        messages.success(self.request, "Region updated successfully.")
        return super().form_valid(form)


class RegionDeleteView(SettingsManageMixin, DeleteView):
    model = Region
    template_name = "global_setup/region_confirm_delete.html"
    success_url = reverse_lazy("global_setup:region-list")


class BranchListView(SettingsAccessMixin, ListView):
    model = Branch
    template_name = "global_setup/branch_list.html"
    context_object_name = "branches"
    paginate_by = 20
    ordering = ["branch_ref"]


class BranchCreateView(SettingsManageMixin, CreateView):
    model = Branch
    template_name = "global_setup/branch_form.html"
    form_class = BranchForm
    success_url = reverse_lazy("global_setup:branch-list")

    def form_valid(self, form):
        messages.success(self.request, "Branch created successfully.")
        return super().form_valid(form)


class BranchUpdateView(SettingsManageMixin, UpdateView):
    model = Branch
    template_name = "global_setup/branch_form.html"
    form_class = BranchForm
    success_url = reverse_lazy("global_setup:branch-list")

    def form_valid(self, form):
        messages.success(self.request, "Branch updated successfully.")
        return super().form_valid(form)


class BranchDeleteView(SettingsManageMixin, DeleteView):
    model = Branch
    template_name = "global_setup/branch_confirm_delete.html"
    success_url = reverse_lazy("global_setup:branch-list")


class DepartmentListView(SettingsAccessMixin, ListView):
    model = Department
    template_name = "global_setup/department_list.html"
    context_object_name = "departments"
    ordering = ["department_ref"]


class DepartmentCreateView(SettingsManageMixin, CreateView):
    model = Department
    template_name = "global_setup/department_form.html"
    form_class = DepartmentForm
    success_url = reverse_lazy("global_setup:department-list")

    def form_valid(self, form):
        messages.success(self.request, "Department created successfully.")
        return super().form_valid(form)


class DepartmentUpdateView(SettingsManageMixin, UpdateView):
    model = Department
    template_name = "global_setup/department_form.html"
    form_class = DepartmentForm
    success_url = reverse_lazy("global_setup:department-list")

    def form_valid(self, form):
        messages.success(self.request, "Department updated successfully.")
        return super().form_valid(form)


class DepartmentDeleteView(SettingsManageMixin, DeleteView):
    model = Department
    template_name = "global_setup/department_confirm_delete.html"
    success_url = reverse_lazy("global_setup:department-list")


class MinistryListView(SettingsAccessMixin, ListView):
    model = Ministry
    template_name = "global_setup/ministry_list.html"
    context_object_name = "ministries"
    ordering = ["name_lang1"]


class MinistryCreateView(SettingsManageMixin, CreateView):
    model = Ministry
    template_name = "global_setup/ministry_form.html"
    form_class = MinistryForm
    success_url = reverse_lazy("global_setup:ministry-list")

    def form_valid(self, form):
        messages.success(self.request, "Ministry created successfully.")
        return super().form_valid(form)


class MinistryUpdateView(SettingsManageMixin, UpdateView):
    model = Ministry
    template_name = "global_setup/ministry_form.html"
    form_class = MinistryForm
    success_url = reverse_lazy("global_setup:ministry-list")

    def form_valid(self, form):
        messages.success(self.request, "Ministry updated successfully.")
        return super().form_valid(form)


class MinistryDeleteView(SettingsManageMixin, DeleteView):
    model = Ministry
    template_name = "global_setup/ministry_confirm_delete.html"
    success_url = reverse_lazy("global_setup:ministry-list")


class PositionListView(SettingsAccessMixin, ListView):
    model = Position
    template_name = "global_setup/position_list.html"
    context_object_name = "positions"
    ordering = ["name_lang1"]


class PositionCreateView(SettingsManageMixin, CreateView):
    model = Position
    template_name = "global_setup/position_form.html"
    form_class = PositionForm
    success_url = reverse_lazy("global_setup:position-list")

    def form_valid(self, form):
        messages.success(self.request, "Position created successfully.")
        return super().form_valid(form)


class PositionUpdateView(SettingsManageMixin, UpdateView):
    model = Position
    template_name = "global_setup/position_form.html"
    form_class = PositionForm
    success_url = reverse_lazy("global_setup:position-list")

    def form_valid(self, form):
        messages.success(self.request, "Position updated successfully.")
        return super().form_valid(form)


class PositionDeleteView(SettingsManageMixin, DeleteView):
    model = Position
    template_name = "global_setup/position_confirm_delete.html"
    success_url = reverse_lazy("global_setup:position-list")


class CurrencyListView(SettingsAccessMixin, ListView):
    model = Currency
    template_name = "global_setup/currency_list.html"
    context_object_name = "currencies"
    ordering = ["currency_ref"]


class CurrencyCreateView(SettingsManageMixin, CreateView):
    model = Currency
    template_name = "global_setup/currency_form.html"
    form_class = CurrencyForm
    success_url = reverse_lazy("global_setup:currency-list")

    def form_valid(self, form):
        messages.success(self.request, "Currency created successfully.")
        return super().form_valid(form)


class CurrencyUpdateView(SettingsManageMixin, UpdateView):
    model = Currency
    template_name = "global_setup/currency_form.html"
    form_class = CurrencyForm
    success_url = reverse_lazy("global_setup:currency-list")

    def form_valid(self, form):
        messages.success(self.request, "Currency updated successfully.")
        return super().form_valid(form)


class CurrencyDeleteView(SettingsManageMixin, DeleteView):
    model = Currency
    template_name = "global_setup/currency_confirm_delete.html"
    success_url = reverse_lazy("global_setup:currency-list")


class DefaultInfoUpdateView(SettingsManageMixin, TemplateView):
    template_name = "global_setup/default_info_form.html"

    def get(self, request, *args, **kwargs):
        obj = DefaultInfo.objects.order_by("-id").first()
        form = DefaultInfoForm(instance=obj)
        return self.render_to_response({"form": form, "object": obj, "title": "Default Information"})

    def post(self, request, *args, **kwargs):
        obj = DefaultInfo.objects.order_by("-id").first()
        form = DefaultInfoForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Default settings updated successfully.")
            return redirect("global_setup:index")
        return self.render_to_response({"form": form, "object": obj, "title": "Default Information"})
