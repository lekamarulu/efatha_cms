from django.shortcuts import render

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy

from global_setup.lookup.forms.region import RegionForm, RegionFormSet, RegionUpdateForm
from global_setup.models import Region


# Regions
class RegionsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Region
    columns = ['id', 'region_ref', '', 'name_lang1', 'name_lang2', '']
    order_columns = ['name_lang1']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(region_ref__icontains=search) | \
                Q(name_lang2__icontains=search)
            )

        return qs


class RegionCreateView(CreateView):
    model = Region
    form_class = RegionForm
    template_name = 'main/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(RegionCreateView, self).get_context_data(**kwargs)

        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = RegionFormSet(self.request.POST)
            context['formset'].full_clean()
        else:
            context['formset'] = RegionFormSet(queryset=Region.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:project:region_create')
        context['title'] = 'Regions'
        context['form_id'] = 'region-create-form'
        context['button_id'] = 'btn-region-save'
        context['button_close'] = 'btn-region-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 3

        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Ref',
                'type': 'text',
                'width': "20%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Name Eng',
                'type': 'text',
                'width': "40%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Name Swa',
                'type': 'text',
                'width': "40%",
                'class': '',
                'template': ''
            }
        ]
        context['prefix'] = 'region_set'

        return context

    def post(self, request, *args, **kwargs):
        formset = RegionFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)
        else:
            return HttpResponseRedirect('/')
            # return self.form_invalid(formset)

    def form_valid(self, formset):
        subform = formset.save(commit=False)
        with transaction.atomic():
            try:
                # lastrecord = Region.objects.order_by('-id').first()
                #
                # if lastrecord is None:
                #     last_id = 0
                # else:
                #     last_id = lastrecord.autoref
                #     if last_id is None:
                #         last_id = 0

                if formset.is_valid():
                    # for sform in formset.forms:
                    #     last_id = last_id + 1
                    #     region = sform.save(commit=False)
                    #     region.region_ref = last_id
                    #     region.save()
                    #     last_id = region.id

                    formset.save()
                    return JsonResponse({'success': 'REGION has been created successfully'})
                else:
                    response = {'formset_error': subform.errors}
                    return render(self.request, self.template_name, context={'formset': subform})

            except Exception as e:
                return JsonResponse({'error': f'{e}'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))


class RegionUpdateView(LoginRequiredMixin, UpdateView):
    model = Region
    form_class = RegionUpdateForm
    template_name = 'main/edit_form.html'

    def get_context_data(self, **kwargs):
        context = super(RegionUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Region'
        context['objectname'] = 'region'
        return context

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(RegionUpdateView, self).get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            try:
                with transaction.atomic():
                    region = form.save()
                    if region:
                        response = {'success': 'REGION has been updated successfully'}
                    else:
                        response = {'error': 'REGION could not be updated'}
                return JsonResponse(response)

            except IntegrityError as r:
                return JsonResponse({'error': f'{r}'})

            except Exception as e:
                return JsonResponse({'error': f'{e}'})

#
# class RegionDetailView(LoginRequiredMixin, DetailView):
#     model = Region
#     template_name = 'setup/project/snippets/region/detail.html'


class RegionDeleteView(LoginRequiredMixin, DeleteView):
    model = Region

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'REGION has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'REGION could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this REGION has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)
