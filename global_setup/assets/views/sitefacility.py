from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.shortcuts import render
from django.utils.encoding import force_text

from global_setup.fixed_assets.forms.sitefacility import SitefacilityUpdateForm, SitefacilityFormSet
from main.models import Site, Sitefacility, Sitelocation
from fixed_assets.forms.templateheaders import SiteHeaderForm, SitelocationHeaderForm


class SitefacilitysListJson(LoginRequiredMixin, BaseDatatableView):
    model = Sitefacility

    columns = ['autoref'
        , 'site'
        , 'facilitytype'
        , 'facilityid'
        , 'facilitydesc'
        , 'assetlocationid'
        # , 'facilitytype'
        , 'assetcustodian', '']

    def get_initial_queryset(self):
        return Sitefacility.objects.filter(site__companyregion__userregion__userid=self.request.user)

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(site__icontains=search) | \
                Q(sitelocation__locationid__icontains=search) | \
                Q(assetlocationid__icontains=search) | \
                Q(facilitytype__icontains=search) | \
                # Q(assetcustodian__title__icontains=search) | \
                Q(facilitydesc__icontains=search)
            )

        site = self.request.GET.get('site', None)
        if site:
            qs = qs.filter(site__autoref=site, )

        location = self.request.GET.get('location', None)
        print(location)
        if location:
            qs = qs.filter(sitelocation__autoref=location, )

        return qs


class SitefacilityCreateView(UpdateView):
    model = Sitelocation
    form_class = SitelocationHeaderForm
    template_name = 'fixed_assets/shared/formset_create.html'
    success_url = reverse_lazy('global_setup:fixed_assets:index')

    def get_success_url(self):
        return reverse_lazy('global_setup:fixed_assets:sitefacility_create', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):
        site_ref = self.request.GET.get('site_ref')
        site = Site.objects.filter(autoref=site_ref)
        context = super(SitefacilityCreateView, self).get_context_data(**kwargs)
        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = SitefacilityFormSet(self.request.POST, instance=self.object)
            context['formset'].full_clean()
        else:
            formset = context['formset'] = SitefacilityFormSet(instance=self.object,
                                                               form_kwargs={
                                                                   'site_ref': site_ref
                                                               },
                                                               queryset=Sitefacility.objects.none())

            context['formset'] = formset

        context['ref'] = self.object.pk
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:sitefacility_create', kwargs={'pk': self.object.pk})
        context['title'] = 'Site Location Registration'
        context['form_id'] = 'sitefacility-create-form'
        context['button_id'] = 'btn-sitefacility-save'
        context['button_close'] = 'btn-sitefacility-create-close'
        context['total_forms'] = 2
        context['total_columns'] = 4
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Facility ID',
                'type': 'text',
                'width': "25%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Description',
                'type': 'text',
                'width': "30%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col3',
                'caption': 'Facility Type',
                'type': 'text',
                'width': "25%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col4',
                'caption': 'Custodian',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'sitefacility_set'
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']

        with transaction.atomic():
            if formset.is_valid() and form.is_valid():
                formset.instance = self.object
                formset.save()

                return JsonResponse({'success': 'Site facility has been created successfully'})
            else:
                response = {'form_error': form.errors, 'formset_error': formset.errors}
                return render(self.request, self.template_name, context={'form': form, 'formset': formset})


class SitefacilityUpdateView(LoginRequiredMixin, UpdateView):
    model = Sitefacility
    form_class = SitefacilityUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(SitefacilityUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Site Facility'
        context['objectname'] = 'sitefacility'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(SitefacilityUpdateView, self).get_form_kwargs()
        kwargs.update({
            'request': self.request,
            'site_ref': self.object.site.autoref,
            'location_ref': self.object.sitelocation.autoref
        })
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                sitefacility = form.save()
                if sitefacility:
                    response = {'success': 'Site Facility has been updated successfully'}
                else:
                    response = {'error': 'Site Facility could not be updated'}
            return JsonResponse(response)


class SitefacilityDetailView(LoginRequiredMixin, DetailView):
    model = Sitefacility
    template_name = 'fixed_assets/snippets/sitefacility/detail.html'


class SitefacilityDeleteView(LoginRequiredMixin, DeleteView):
    model = Sitefacility

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Site Facility has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Site Facility could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Site Facility has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
