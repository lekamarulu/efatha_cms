from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.db import transaction, IntegrityError

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

from main.models import Companyregion, Site, Assetcategory, Sitelocation, Assetsubcategory

from global_setup.fixed_assets.forms.site import SiteFormSet, SiteUpdateForm
from project.forms.templateheaders import RegionHeaderForm


class SitesListJson(LoginRequiredMixin, BaseDatatableView):
    model = Site
    columns = ['autoref', 'companyregion', 'siteid', 'sitedesc', '']

    def get_initial_queryset(self):
        return Site.objects.filter(companyregion__userregion__userid=self.request.user)

    def filter_queryset(self, qs):

        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(companyregion__regionid__icontains=search) | \
                Q(sitedesc__icontains=search)
            )

        region = self.request.GET.get('region', None)
        if region:
            qs = qs.filter(companyregion__autoref=region, )
        return qs


class SiteCreateView(UpdateView):
    # model = Companyregion
    # fields = ['autoref', 'regionid', 'regionname']
    model = Companyregion
    form_class = RegionHeaderForm
    template_name = 'fixed_assets/shared/formset_create.html'
    success_url = reverse_lazy('global_setup:fixed_assets:index')

    def get_success_url(self):
        return reverse_lazy('global_setup:fixed_assets:site_create', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):

        context = super(SiteCreateView, self).get_context_data(**kwargs)
        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = SiteFormSet(self.request.POST, instance=self.object)
            context['formset'].full_clean()
        else:
            context['formset'] = SiteFormSet(instance=self.object,
                                             queryset=Site.objects.none())

        context['ref'] = self.object.pk
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:site_create', kwargs={'pk': self.object.pk})
        context['title'] = 'Site Registration'
        context['form_id'] = 'site-create-form'
        context['save_label'] = 'Save'
        # context['col1'] = 'Site ID'
        # context['col2'] = 'Description'
        context['button_id'] = 'btn-site-save'
        context['button_close'] = 'btn-site-create-close'
        context['total_forms'] = 2
        context['total_columns'] = 2
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Site Id',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Site Name',
                'type': 'text',
                'width': "80%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'site_set'

        return context

    def form_valid(self, form):
        context = self.get_context_data(form=form)
        formset = context['formset']
        if formset.is_valid():
            # response = super().form_valid(form)
            formset.instance = self.object
            formset.save()  # save and stay there....
            return JsonResponse({'success': 'Site has been created successfully'})

        else:
            return super().form_invalid(form)


class SiteDetailView(LoginRequiredMixin, DetailView):
    model = Site
    template_name = 'fixed_assets/snippets/site/detail.html'


class SiteUpdateView(LoginRequiredMixin, UpdateView):
    model = Site
    form_class = SiteUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(SiteUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Site'
        context['objectname'] = 'site'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(SiteUpdateView, self).get_form_kwargs()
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
                    response = {'success': 'Site has been updated successfully'}
                else:
                    response = {'error': 'Site could not be updated'}
            return JsonResponse(response)


class SiteDeleteView(LoginRequiredMixin, DeleteView):
    model = Site

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Site has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Site could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this site has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
