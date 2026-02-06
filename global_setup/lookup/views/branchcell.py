from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.lookup.forms.branchcell import BranchcellUpdateForm, BranchcellCreateForm
from global_setup.models import Branchcell


# Branchcell
# class BranchcellListJson(LoginRequiredMixin, BaseDatatableView):
class BranchcellsListJson(BaseDatatableView):
    model = Branchcell

    # Order matters – must match frontend DataTables columns
    columns = [
        'id',
        'branch',
        'branch_ref',
        'cell_id',
        'name_lang1',
        ''  # for action buttons (edit/delete)
    ]

    order_columns =columns

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)

        if search:
            qs = qs.filter(
                Q(branchcell_ref__icontains=search) |
                Q(name_lang1__icontains=search)
            )

        return qs


# class BranchcellCreateView(LoginRequiredMixin, CreateView):
class BranchcellCreateView(CreateView):
    template_name = 'lookup/snippets/create_form.html'
    form_class = BranchcellCreateForm

    def get_context_data(self, **kwargs):
        context = super(BranchcellCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Branchcell'
        return context

    def form_valid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest' and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    form_data = form.cleaned_data
                    branchcell = form.save(commit=False)
                    branch = branchcell.branch
                    branchcell.branch_ref = branch.branch_ref
                    branchcell.save()

                    if branchcell:
                        return JsonResponse({
                            'success': True,
                            'message': 'Branchcell saved successfully'
                        })
                    else:
                        return JsonResponse({
                            'success': False,
                            'error': 'Branchcell could not be saved'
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


# class BranchcellUpdateView(LoginRequiredMixin, UpdateView):
class BranchcellUpdateView(UpdateView):
    model = Branchcell
    form_class = BranchcellUpdateForm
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
                return JsonResponse({'success': 'BRANCHCELL has been updated successfully'})
            except Exception as e:
                return JsonResponse({'error': str(e)})
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})
        return super().form_invalid(form)


# class BranchcellDetailView(LoginRequiredMixin, DetailView):
class BranchcellDetailView(DetailView):
    model = Branchcell
    template_name = 'lookup/snippets/detail/branchcell.html'


# class BranchcellDeleteView(LoginRequiredMixin, DeleteView):
class BranchcellDeleteView(DeleteView):
    model = Branchcell

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'BRANCHCELL has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'BRANCHCELL could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this BRANCHCELL has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)


