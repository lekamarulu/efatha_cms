from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy, reverse

from main.models import Assetmodel
from global_setup.fixed_assets.forms.assetmodel import AssetmodelForm, AssetmodelFormSet, AssetmodelUpdateForm


# Asset models
class AssetmodelsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetmodel
    columns = ['autoref', 'model', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(model__icontains=search)
            )
        return qs


class AssetmodelCreateView(CreateView):
    model = Assetmodel
    form_class = AssetmodelForm
    template_name = 'fixed_assets/shared/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(AssetmodelCreateView, self).get_context_data(**kwargs)
        context['formset'] = AssetmodelFormSet(queryset=Assetmodel.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:assetmodel_create')
        context['title'] = 'Asset Model Registration'
        context['form_id'] = 'assetmodel-create-form'
        # context['col1'] = 'Facility'
        context['button_id'] = 'btn-assetmodel-save'
        context['button_close'] = 'btn-assetmodel-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 1
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Asset Models',
                'type': 'text',
                'width': "100%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'assetmodel_set'
        return context

    def post(self, request, *args, **kwargs):
        formset = AssetmodelFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)

    def form_valid(self, formset):
        formset.save()
        # return HttpResponseRedirect('/')
        return JsonResponse({'success': 'Asset Model has been created successfully'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))


class AssetmodelUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetmodel
    form_class = AssetmodelUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetmodelUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Model'
        context['objectname'] = 'assetmodel'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetmodelUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                assetmodel = form.save()
                if assetmodel:
                    response = {'success': 'Asset model has been updated successfully'}
                else:
                    response = {'error': 'Asset model could not be updated'}
            return JsonResponse(response)


class AssetmodelDetailView(LoginRequiredMixin, DetailView):
    model = Assetmodel
    template_name = 'fixed_assets/snippets/assetmodel/detail.html'


class AssetmodelDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetmodel

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset model has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset model could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Asset model has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
