from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.lookup.forms.branch import BranchUpdateForm, BranchCreateForm
from global_setup.models import Branch


# Branches
# class BranchesListJson(LoginRequiredMixin, BaseDatatableView):
class BranchesListJson(BaseDatatableView):
    model = Branch

    # Order matters – must match frontend DataTables columns
    columns = [
        'id',
        'region',
        'region_ref',
        'branch_ref',
        'name_lang1',
        'latitude',
        'longitude',
        'photo',
        'photo_date_updated',
        'is_collection',
        'date_created',
        ''  # for action buttons (edit/delete)
    ]

    order_columns = [
        'id',
        'branch_ref',
        'name_lang1',
        'region__id',
        'region_ref',
        'latitude',
        'longitude',
        'photo',
        'photo_date_updated',
        'is_collection',
        'date_created',
    ]

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)

        if search:
            qs = qs.filter(
                Q(branch_ref__icontains=search) |
                Q(name_lang1__icontains=search) |
                Q(region__name__icontains=search) |
                Q(region_ref__icontains=search)
            )

        return qs


# class BranchCreateView(LoginRequiredMixin, CreateView):
class BranchCreateView(CreateView):
    template_name = 'lookup/snippets/create_form.html'
    form_class = BranchCreateForm

    def get_context_data(self, **kwargs):
        context = super(BranchCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Branch'
        return context

    def form_valid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest' and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    form_data = form.cleaned_data
                    branch = form.save(commit=False)
                    region = branch.region
                    branch.region_ref = region.region_ref
                    branch.save()

                    if branch:
                        return JsonResponse({
                            'success': True,
                            'message': 'Branch saved successfully'
                        })
                    else:
                        return JsonResponse({
                            'success': False,
                            'error': 'Branch could not be saved'
                        })

            except Exception as e:
                return JsonResponse({
                    'success': False,
                    'error': str(e)
                }, status=500)

        return super().form_valid(form)

    def form_invalid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            errors = [error for field in form.errors for error in form.errors[field]]
            return JsonResponse({
                'success': False,
                'errors': errors
            }, status=400)

        return super().form_invalid(form)


# class BranchUpdateView(LoginRequiredMixin, UpdateView):
class BranchUpdateView(UpdateView):
    model = Branch
    form_class = BranchUpdateForm
    template_name = 'main/edit_form.html'
    success_url = reverse_lazy('global_setup:lookup:index')

    def is_ajax(self):
        return self.request.headers.get('x-requested-with') == 'XMLHttpRequest'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_valid(self, form):
        if self.is_ajax():
            try:
                with transaction.atomic():
                    form.save()
                return JsonResponse({'success': 'BRANCH has been updated successfully'})
            except Exception as e:
                return JsonResponse({'error': str(e)})
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})
        return super().form_invalid(form)


# class BranchDetailView(LoginRequiredMixin, DetailView):
class BranchDetailView(DetailView):
    model = Branch
    template_name = 'lookup/snippets/detail/branch.html'


# class BranchDeleteView(LoginRequiredMixin, DeleteView):
class BranchDeleteView(DeleteView):
    model = Branch

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'BRANCH has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'BRANCH could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this BRANCH has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)


