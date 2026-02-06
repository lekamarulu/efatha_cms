import sys

from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.db import transaction, IntegrityError

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.fixed_assets.forms.assetcategory import AssetcategoryCreateForm, AssetcategoryUpdateForm

# Assetcategorys
from main.models import Assetcategory


class AssetcategorysListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetcategory
    columns = ['autoref'
        , 'categoryid'
        , 'category'
        , 'lifeyears'
        , 'lifeuom'
        , 'deprmethod'
        , 'deprrate'
        , 'accumdeprcode'
        , 'deprcode'
        , 'accumimpaircode'
        , 'impairmentcode', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(categoryid__icontains=search) | \
                Q(category__icontains=search) | \
                Q(deprmethod__methoddesc__icontains=search)
            )

        return qs


class AssetcategoryCreateView(LoginRequiredMixin, CreateView):
    template_name = 'fixed_assets/shared/create_form.html'
    form_class = AssetcategoryCreateForm

    def get_context_data(self, **kwargs):
        context = super(AssetcategoryCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Category'
        context['objectname'] = 'assetcategory'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetcategoryCreateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_valid(self, form):
        data = form.cleaned_data
        if self.request.is_ajax() and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    site_fm = form.save(commit=False)
                    site_fm.deprate = 100.0/site_fm.lifeyears
                    site_fm = form.save()
                    # context['assetcategories'] = Assetcategory.objects.all()

                    if site_fm:
                        return JsonResponse({'success': 'Asset category saved successfully'})

                    else:
                        return JsonResponse({'error': 'Asset category could not be saved'})
            except Exception as e:
                print("Unexpected error:", sys.exc_info())
                return JsonResponse({'error': 'Something went wrong while saving Assetcategory,'
                                              ' Please try again!'})


class AssetcategoryUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetcategory
    form_class = AssetcategoryUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetcategoryUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Category'
        context['objectname'] = 'assetcategory'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetcategoryUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                site = form.save()
                if site:
                    response = {'success': 'Asset Category has been updated successfully'}
                else:
                    response = {'error': 'Asset Category could not be updated'}
            return JsonResponse(response)


class AssetcategoryDetailView(LoginRequiredMixin, DetailView):
    model = Assetcategory
    template_name = 'fixed_assets/snippets/assetcategory/detail.html'


class AssetcategoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetcategory

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset Category has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset Category could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this asset category has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
