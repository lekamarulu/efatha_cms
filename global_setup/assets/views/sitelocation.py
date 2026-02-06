from django.http import JsonResponse
from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.db import transaction, IntegrityError

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.fixed_assets.forms.sitelocation import SitelocationFormSet, SitelocationUpdateForm
from main.models import Site, Sitelocation
from fixed_assets.forms.templateheaders import SiteHeaderForm


class SitelocationsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Sitelocation
    columns = ['autoref', 'site', 'locationid', 'locationdesc', '']

    def get_initial_queryset(self):
        return Sitelocation.objects.filter(site__companyregion__userregion__userid=self.request.user)

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(site__siteid__icontains=search) | \
                Q(site__sitedesc__icontains=search) | \
                Q(locationid__icontains=search) | \
                Q(locationdesc__icontains=search)
            )
        site = self.request.GET.get('site', None)
        if site:
            qs = qs.filter(site__autoref=site, )
        return qs


class SitelocationCreateView(UpdateView):
    # model = Site
    # fields = ['autoref', 'siteid', 'sitedesc']
    model = Site
    form_class = SiteHeaderForm
    template_name = 'fixed_assets/shared/formset_create.html'
    success_url = reverse_lazy('global_setup:fixed_assets:index')

    def get_success_url(self):
        return reverse_lazy('global_setup:fixed_assets:sitelocation_create', kwargs={'pk': self.object.pk})

    def get_context_data(self, **kwargs):

        context = super(SitelocationCreateView, self).get_context_data(**kwargs)
        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = SitelocationFormSet(self.request.POST, instance=self.object)
            context['formset'].full_clean()
        else:
            context['formset'] = SitelocationFormSet(instance=self.object,
                                                     queryset=Sitelocation.objects.none())

        context['ref'] = self.object.pk
        context['reverse'] = reverse_lazy('global_setup:fixed_assets:sitelocation_create', kwargs={'pk': self.object.pk})
        context['title'] = 'Site Location Registration'
        context['form_id'] = 'sitelocation-create-form'
        # context['col1'] = 'Site Location ID'
        # context['col2'] = 'Description'
        context['button_id'] = 'btn-sitelocation-save'
        context['button_close'] = 'btn-sitelocation-create-close'
        context['total_forms'] = 2
        context['total_columns'] = 2
        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Location Id',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Location Name',
                'type': 'text',
                'width': "80%",
                'class': '',
                'template': ''
            },
        ]
        context['prefix'] = 'sitelocation_set'
        return context

    def form_valid(self, form):
        context = self.get_context_data(form=form)
        formset = context['formset']
        if formset.is_valid():
            formset.instance = self.object
            formset.save()  # save and stay there....
            return JsonResponse({'success': 'Sitelocation has been created successfully'})

        else:
            return super().form_invalid(form)


class SitelocationUpdateView(LoginRequiredMixin, UpdateView):
    model = Sitelocation
    form_class = SitelocationUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(SitelocationUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Site Location'
        context['objectname'] = 'sitelocation'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(SitelocationUpdateView, self).get_form_kwargs()
        kwargs.update({
            'request': self.request,
            'site_ref': self.object.site.autoref
        })
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                sitelocation = form.save()
                if sitelocation:
                    response = {'success': 'Site location has been updated successfully'}
                else:
                    response = {'error': 'Site location could not be updated'}
            return JsonResponse(response)


class SitelocationDetailView(LoginRequiredMixin, DetailView):
    model = Sitelocation
    template_name = 'fixed_assets/snippets/sitelocation/detail.html'


class SitelocationDeleteView(LoginRequiredMixin, DeleteView):
    model = Sitelocation

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Site location has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Site location could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Site location has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
