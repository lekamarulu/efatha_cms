from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy, reverse

from main.models import Assetconditionref
from global_setup.fixed_assets.forms.assetconditionref import AssetconditionrefForm, AssetconditionrefFormSet, AssetconditionrefUpdateForm


# Facility types
class AssetconditionrefsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetconditionref
    columns = ['autoref', 'condition', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(condition__icontains=search)
            )
        return qs


class AssetconditionrefCreateView(CreateView):
    model = Assetconditionref
    form_class = AssetconditionrefForm
    template_name = 'fixed_assets/shared/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(AssetconditionrefCreateView, self).get_context_data(**kwargs)
        context['formset'] = AssetconditionrefFormSet(queryset=Assetconditionref.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:assetconditionref_create')
        context['title'] = 'Asset Condition Registration'
        context['form_id'] = 'assetconditionref-create-form'
        # context['col1'] = 'Facility'
        context['button_id'] = 'btn-assetconditionref-save'
        context['button_close'] = 'btn-assetconditionref-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 1
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Asset Conditions',
                'type': 'text',
                'width': "100%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'assetconditionref_set'
        return context

    def post(self, request, *args, **kwargs):
        formset = AssetconditionrefFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)

    def form_valid(self, formset):
        formset.save()
        # return HttpResponseRedirect('/')
        return JsonResponse({'success': 'Asset Condition has been created successfully'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))


class AssetconditionrefUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetconditionref
    form_class = AssetconditionrefUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetconditionrefUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Condition'
        context['objectname'] = 'condition'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetconditionrefUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                assetconditionref = form.save()
                if assetconditionref:
                    response = {'success': 'Asset Condition has been updated successfully'}
                else:
                    response = {'error': 'Asset Condition could not be updated'}
            return JsonResponse(response)


class AssetconditionrefDetailView(LoginRequiredMixin, DetailView):
    model = Assetconditionref
    template_name = 'fixed_assets/snippets/assetconditionref/detail.html'


class AssetconditionrefDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetconditionref

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset Condition has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset Condition could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Condition has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
