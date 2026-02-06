from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.db import transaction, IntegrityError, connection

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

from fixed_assets.forms.templateheaders import AssetcategoryHeaderForm
from main.models import Assetcategory, Usefulliferef

from global_setup.fixed_assets.forms.usefulliferef import UsefulliferefFormSet, UsefulliferefUpdateForm


class UsefulliferefsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Usefulliferef
    columns = ['autoref'
        , 'assetcategory.categoryid'
        , 'assetcategory'
        , 'assetconditionref'
        , 'extrayears', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(assetcategory__category__icontains=search) | \
                Q(assetconditionref__condition__icontains=search)
            )

        category = self.request.GET.get('category', None)
        if category:
            qs = qs.filter(assetcategory__autoref=category, )

        return qs


class UsefulliferefCreateView(UpdateView):
    model = Assetcategory
    form_class = AssetcategoryHeaderForm
    template_name = 'fixed_assets/shared/formset_update.html'
    success_url = reverse_lazy('global_setup:fixed_assets:index')

    def get_success_url(self):
        return reverse_lazy('global_setup:fixed_assets:usefulliferef_create', kwargs={'pk': self.object.pk})

    def insert_usefulliferef(self):
        categoryid = self.object.categoryid
        if categoryid:
            with connection.cursor() as cursor:
                cursor.execute('EXEC dbo.spFAInsertUsefullife @categoryid=%s', [categoryid])
                cursor.close()
        return

    def get_context_data(self, **kwargs):
        self.insert_usefulliferef()
        context = super(UsefulliferefCreateView, self).get_context_data(**kwargs)
        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = UsefulliferefFormSet(self.request.POST, instance=self.object)
            context['formset'].full_clean()
        else:
            context['formset'] = UsefulliferefFormSet(instance=self.object,
                                                      queryset=Usefulliferef.objects.all())

        context['ref'] = self.object.pk
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:usefulliferef_create',
                                          kwargs={'pk': self.object.pk})
        context['title'] = 'Category Useful Life'
        context['form_id'] = 'usefulliferef-create-form'
        context['button_id'] = 'btn-usefulliferef-save'
        context['button_close'] = 'btn-usefulliferef-create-close'
        context['total_forms'] = 2
        context['total_columns'] = 2
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Asset Condition',
                'type': 'text',
                'width': "30%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Extra Years',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'usefulliferef_set'
        return context

    def form_valid(self, form):
        context = self.get_context_data(form=form)
        formset = context['formset']
        if formset.is_valid():
            formset.instance = self.object
            formset.save()  # save and stay there....
            return JsonResponse({'success': 'Asset useful life has been updated successfully'})

        else:
            return super().form_invalid(form)


class UsefulliferefUpdateView(LoginRequiredMixin, UpdateView):
    model = Usefulliferef
    form_class = UsefulliferefUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(UsefulliferefUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Category Useful Life'
        context['objectname'] = 'usefulliferef'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(UsefulliferefUpdateView, self).get_form_kwargs()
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
                    response = {'success': 'Asset Category Useful Life has been updated successfully'}
                else:
                    response = {'error': 'Asset Category Useful Life could not be updated'}
            return JsonResponse(response)


class UsefulliferefDetailView(LoginRequiredMixin, DetailView):
    model = Usefulliferef
    template_name = 'fixed_assets/snippets/usefulliferef/detail.html'


class UsefulliferefDeleteView(LoginRequiredMixin, DeleteView):
    model = Usefulliferef

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Asset Category Useful Life has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Asset Category Useful Life could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this asset subcategory has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
