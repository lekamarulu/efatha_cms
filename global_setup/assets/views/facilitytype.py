from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy, reverse

from main.models import Facilitytype
from global_setup.fixed_assets.forms.facilitytype import FacilitytypeForm, FacilitytypeFormSet, FacilitytypeUpdateForm


# Facility types
class FacilitytypesListJson(LoginRequiredMixin, BaseDatatableView):
    model = Facilitytype
    columns = ['autoref', 'facilitytype', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(facilitytype__icontains=search)
            )
        return qs


class FacilitytypeCreateView(CreateView):
    model = Facilitytype
    form_class = FacilitytypeForm
    template_name = 'fixed_assets/shared/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(FacilitytypeCreateView, self).get_context_data(**kwargs)
        context['formset'] = FacilitytypeFormSet(queryset=Facilitytype.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:facilitytype_create')
        context['title'] = 'Asset Facility Type Registration'
        context['form_id'] = 'facilitytype-create-form'
        # context['col1'] = 'Facility'
        context['button_id'] = 'btn-facilitytype-save'
        context['button_close'] = 'btn-facilitytype-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 1
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Facility Types',
                'type': 'text',
                'width': "100%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'facilitytype_set'
        return context

    def post(self, request, *args, **kwargs):
        formset = FacilitytypeFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)

    def form_valid(self, formset):
        formset.save()
        # return HttpResponseRedirect('/')
        return JsonResponse({'success': 'Facility Type has been created successfully'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))


class FacilitytypeUpdateView(LoginRequiredMixin, UpdateView):
    model = Facilitytype
    form_class = FacilitytypeUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(FacilitytypeUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Facility Type'
        context['objectname'] = 'facilitytype'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(FacilitytypeUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                facilitytype = form.save()
                if facilitytype:
                    response = {'success': 'Facility type has been updated successfully'}
                else:
                    response = {'error': 'Facility type could not be updated'}
            return JsonResponse(response)


class FacilitytypeDetailView(LoginRequiredMixin, DetailView):
    model = Facilitytype
    template_name = 'fixed_assets/snippets/facilitytype/detail.html'


class FacilitytypeDeleteView(LoginRequiredMixin, DeleteView):
    model = Facilitytype

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Facility type has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Facility type could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Facility type has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
