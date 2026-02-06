from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.fixed_assets.forms.assetcustodian import AssetcustodianForm, AssetcustodianFormSet, AssetcustodianUpdateForm
from main.models import Assetcustodian


# Asset custodians
class AssetcustodiansListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetcustodian
    columns = ['autoref', 'custodianid', 'title', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(custodianid__icontains=search) | \
                Q(title__icontains=search)
            )

        return qs


class AssetcustodianCreateView(CreateView):
    model = Assetcustodian
    form_class = AssetcustodianForm
    template_name = 'fixed_assets/shared/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(AssetcustodianCreateView, self).get_context_data(**kwargs)
        context['formset'] = AssetcustodianFormSet(queryset=Assetcustodian.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:assetcustodian_create')
        context['title'] = 'Asset Custodian Registration'
        context['form_id'] = 'assetcustodian-create-form'
        # context['col1'] = 'Custodian ID'
        # context['col2'] = 'Name'
        context['button_id'] = 'btn-assetcustodian-save'
        context['button_close'] = 'btn-assetcustodian-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 2
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Custodian Id',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Custodian Name',
                'type': 'text',
                'width': "80%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'assetcustodian_set'
        return context

    def post(self, request, *args, **kwargs):
        formset = AssetcustodianFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)

    def form_valid(self, formset):
        formset.save()
        # return HttpResponseRedirect('/')
        return JsonResponse({'success': 'Asset custodian has been created successfully'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))


class AssetcustodianUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetcustodian
    form_class = AssetcustodianUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetcustodianUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Custodian'
        context['objectname'] = 'assetcustodian'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetcustodianUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                assetcustodian = form.save()
                if assetcustodian:
                    response = {'success': 'Asset custodian has been updated successfully'}
                else:
                    response = {'error': 'Asset custodian could not be updated'}
            return JsonResponse(response)


class AssetcustodianDetailView(LoginRequiredMixin, DetailView):
    model = Assetcustodian
    template_name = 'fixed_assets/snippets/assetcustodian/detail.html'


class AssetcustodianDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetcustodian

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset custodian has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset custodian could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this assetcustodian has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)


#
# class AssetcustodianUpdateView(UpdateView):
#     model = Assetcustodian
#     form_class = AssetcustodianForm
#     template_name_suffix = '_update_form'
#
#     def get_context_data(self, **kwargs):
#         context = super(AssetcustodianUpdateView, self).get_context_data(**kwargs)
#         context['formset'] = AssetcustodianFormSet()
#         return context
#
#     def post(self, request, *args, **kwargs):
#         formset = AssetcustodianFormSet(request.POST)
#         if formset.is_valid():
#             return self.form_valid(formset)
#
#     def form_valid(self, formset):
#         formset.save()
#         return HttpResponseRedirect('/')
#
#     def form_invalid(self, formset):
#         return self.render_to_response(self.get_context_data(formset=formset))
#
