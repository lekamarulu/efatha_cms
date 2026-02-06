from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.db import transaction, IntegrityError

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

from fixed_assets.forms.templateheaders import AssetcategoryHeaderForm
from main.models import Assetcategory, Assetsubcategory

from global_setup.fixed_assets.forms.assetsubcategory import AssetsubcategoryFormSet, AssetsubcategoryUpdateForm


class AssetsubcategorysListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetsubcategory
    columns = ['autoref'
        , 'assetcategory.categoryid'
        , 'assetcategory.category'
        , 'subcategoryid'
        , 'subcategorydesc', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(assetcategory__categoryid__icontains=search) | \
                Q(subcategoryid__icontains=search) | \
                Q(subcategorydesc__icontains=search)
            )

        category = self.request.GET.get('category', None)
        if category:
            qs = qs.filter(assetcategory__autoref=category, )
        return qs


class AssetsubcategoryCreateView(UpdateView):
    model = Assetcategory
    # fields = ['autoref', 'categoryid', 'category']
    form_class = AssetcategoryHeaderForm
    template_name = 'fixed_assets/shared/formset_create.html'
    success_url = reverse_lazy('global_setup:fixed_assets:index')

    def get_success_url(self):
        return reverse_lazy('global_setup:fixed_assets:assetsubcategory_create', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):

        context = super(AssetsubcategoryCreateView, self).get_context_data(**kwargs)
        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = AssetsubcategoryFormSet(self.request.POST, instance=self.object)
            context['formset'].full_clean()
        else:
            context['formset'] = AssetsubcategoryFormSet(instance=self.object,
                                             queryset=Assetsubcategory.objects.none())

        context['ref'] = self.object.pk
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:assetsubcategory_create', kwargs={'pk': self.object.pk})
        context['title'] = self.object.category + ' - Subcategory Registration'
        context['form_id'] = 'assetsubcategory-create-form'
        # context['col1'] = 'Subcategory ID'
        # context['col2'] = 'Description'
        context['button_id'] = 'btn-assetsubcategory-save'
        context['button_close'] = 'btn-assetsubcategory-create-close'
        context['total_forms'] = 2
        context['total_columns'] = 2
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Subcategory Id',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Description',
                'type': 'text',
                'width': "80%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'assetsubcategory_set'
        return context

    def form_valid(self, form):
        context = self.get_context_data(form=form)
        formset = context['formset']
        if formset.is_valid():
            formset.instance = self.object
            formset.save()  # save and stay there....
            return JsonResponse({'success': 'Asset subcategory has been created successfully'})

        else:
            return super().form_invalid(form)


class AssetsubcategoryUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetsubcategory
    form_class = AssetsubcategoryUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetsubcategoryUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Sub Category'
        context['objectname'] = 'assetsubcategory'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetsubcategoryUpdateView, self).get_form_kwargs()
        kwargs.update({
            'request': self.request,
            'category_ref': self.object.assetcategory.autoref
        })
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                site = form.save()
                if site:
                    response = {'success': 'Asset subcategory has been updated successfully'}
                else:
                    response = {'error': 'Asset subcategory could not be updated'}
            return JsonResponse(response)


class AssetsubcategoryDetailView(LoginRequiredMixin, DetailView):
    model = Assetsubcategory
    template_name = 'fixed_assets/snippets/assetsubcategory/detail.html'


class AssetsubcategoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetsubcategory

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset subcategory has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset subcategory could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this asset subcategory has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
