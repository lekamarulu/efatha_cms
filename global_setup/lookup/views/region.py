from django.shortcuts import render

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy

from global_setup.lookup.forms.region import RegionForm, RegionFormSet, RegionUpdateForm, RegionCreateForm
from global_setup.models import Region


# Regions
# class RegionsListJson(LoginRequiredMixin, BaseDatatableView):
class RegionsListJson(BaseDatatableView):
    model = Region
    columns = ['id', 'region_ref', 'name_lang1', 'name_lang2', '']
    order_columns = ['name_lang1']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(region_ref__icontains=search) | \
                Q(name_lang2__icontains=search)
            )

        return qs


# class RegionCreateView(LoginRequiredMixin, CreateView):
class RegionCreateView(CreateView):
    template_name = 'lookup/snippets/create_form.html'
    form_class = RegionCreateForm

    def get_context_data(self, **kwargs):
        context = super(RegionCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Region'
        return context

    def form_valid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest' and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    region = form.save()

                    if region:
                        return JsonResponse({
                            'success': True,
                            'message': 'Region saved successfully'
                        })
                    else:
                        return JsonResponse({
                            'success': False,
                            'error': 'Region could not be saved'
                        })

            except Exception as e:
                return JsonResponse({
                    'success': False,
                    'error': str(e)
                }, status=500)

        return super().form_valid(form)

    def form_invalid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            errors = [error for field in form.errors for error in form.errors[field]]
            return JsonResponse({
                'success': False,
                'errors': errors
            }, status=400)

        return super().form_invalid(form)


# class RegionUpdateView(LoginRequiredMixin, UpdateView):
class RegionUpdateView(UpdateView):
    model = Region
    form_class = RegionUpdateForm
    template_name = 'main/edit_form.html'
    success_url = reverse_lazy('global_setup:lookup:index')

    def is_ajax(self):
        return self.request.headers.get('x-requested-with') == 'XMLHttpRequest'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.update({'request': self.request})
        return kwargs

    def form_valid(self, form):
        if self.is_ajax():
            try:
                with transaction.atomic():
                    form.save()
                return JsonResponse({'success': 'REGION has been updated successfully'})
            except Exception as e:
                return JsonResponse({'error': str(e)})
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})
        return super().form_invalid(form)


# class RegionDetailView(LoginRequiredMixin, DetailView):
class RegionDetailView(DetailView):
    model = Region
    template_name = 'lookup/snippets/detail/region.html'


# class RegionDeleteView(LoginRequiredMixin, DeleteView):
class RegionDeleteView(DeleteView):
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



class RegionTabularCreateView(CreateView):
    model = Region
    form_class = RegionForm
    template_name = 'main/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(RegionTabularCreateView, self).get_context_data(**kwargs)

        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = RegionFormSet(self.request.POST)
            context['formset'].full_clean()
        else:
            context['formset'] = RegionFormSet(queryset=Region.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:lookup:region_create')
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
                'width': "80%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col3',
                'caption': 'Name Swa',
                'type': 'text',
                'width': "0%",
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

