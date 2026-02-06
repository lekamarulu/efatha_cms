import sys

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView, DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

# from main.models import Vwregiondetails


class LookupView(LoginRequiredMixin, TemplateView):
    template_name = 'lookup/index.html'

    def get_context_data(self, *args, **kwargs):
        context = super(LookupView, self).get_context_data(**kwargs)
        context['region_create_form'] = RegionCreateForm
        context['module'] = 'Global Setup'
        context['sub_module'] = 'Lookup'
        context['lookup'] = 'active'
        context['lookup_setup'] = 'active'

        return context


class RegionsView(LoginRequiredMixin, TemplateView):
    template_name = 'lookup/index.html'

    def get_context_data(self, *args, **kwargs):
        context = super(RegionsView, self).get_context_data(**kwargs)
        context['module'] = 'Global Setup'
        context["sub_module"] = 'lookup'
        context['Property and Lease'] = 'active'
        context['lookup'] = 'active'
        context['heading'] = 'lookup'
        context['region_create_form'] = RegionCreateForm

        return context


class RegionsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Region
    # model = Vwregiondetails
    columns = ['autoref', 'regionid', 'regionname', 'address1', 'address2', 'phones', 'get_manager.fullname',
               'regionmanagerid', '']

    def get_initial_queryset(self):
        return region.objects.filter(userregion__userid=self.request.user)

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(regionid__icontains=search) | \
                Q(regionname__icontains=search) | \
                Q(address1__icontains=search) | \
                Q(address2__icontains=search) | \
                Q(phones__icontains=search) | \
                Q(regionmanagerid__icontains=search)
            )

        return qs


class RegionCreateView(LoginRequiredMixin, CreateView):
    form_class = RegionCreateForm
    template_name = 'lookup/snippets/create_form.html'

    def get_context_data(self, **kwargs):
        context = super(RegionCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Region'
        context['objectname'] = 'region'
        return context

    def form_valid(self, form):
        data = form.cleaned_data
        if self.request.is_ajax() and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    region_fm = form.save()
                    if region_fm:
                        return JsonResponse({'success': 'Region saved successfully'})

                    else:
                        return JsonResponse({'error': 'Region could not be saved'})
            except Exception as e:
                print(e)
                return JsonResponse({'error': 'Something went wrong while saving Region,'
                                              ' Please try again!'})


class RegionUpdateView(LoginRequiredMixin, UpdateView):
    model = Region
    form_class = RegionUpdateForm
    template_name = 'lookup/snippets/edit_form.html'

    # template_name = 'lookup/snippets/region_edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(RegionUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Region'
        context['objectname'] = 'region'
        return context

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                region = form.save()
                if region:
                    response = {'success': 'Region has been updated successfully'}
                else:
                    response = {'error': 'Region could not be updated'}
            return JsonResponse(response)


class RegionDetailView(LoginRequiredMixin, DetailView):
    model = Region
    # model = Vwregiondetails
    template_name = 'lookup/snippets/region_detail.html'


class RegionDeleteView(LoginRequiredMixin, DeleteView):
    model = Region

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Region has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Region could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this region has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)

