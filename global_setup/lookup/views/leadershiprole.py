from django.shortcuts import render

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.views.generic import DetailView, UpdateView, DeleteView, CreateView
from django_datatables_view.base_datatable_view import BaseDatatableView
from django.urls import reverse_lazy

from global_setup.lookup.forms.leadershiprole import LeadershiproleForm, LeadershiproleFormSet, LeadershiproleUpdateForm, LeadershiproleCreateForm
from global_setup.models import Leadershiprole


# Leadershiproles
# class LeadershiprolesListJson(LoginRequiredMixin, BaseDatatableView):
class LeadershiprolesListJson(BaseDatatableView):
    model = Leadershiprole
    columns = ['id', 'name_lang1', 'name_lang2', '']
    order_columns = ['name_lang1']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(name_lang1__icontains=search) | \
                Q(name_lang2__icontains=search)
            )

        return qs


# class LeadershiproleCreateView(LoginRequiredMixin, CreateView):
class LeadershiproleCreateView(CreateView):
    template_name = 'lookup/snippets/create_form.html'
    form_class = LeadershiproleCreateForm

    def get_context_data(self, **kwargs):
        context = super(LeadershiproleCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Leadershiprole'
        return context

    def form_valid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest' and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    leadershiprole = form.save()

                    if leadershiprole:
                        return JsonResponse({
                            'success': True,
                            'message': 'Leadershiprole saved successfully'
                        })
                    else:
                        return JsonResponse({
                            'success': False,
                            'error': 'Leadershiprole could not be saved'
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


# class LeadershiproleUpdateView(LoginRequiredMixin, UpdateView):
class LeadershiproleUpdateView(UpdateView):
    model = Leadershiprole
    form_class = LeadershiproleUpdateForm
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
                return JsonResponse({'success': 'LEADERSHIPROLE has been updated successfully'})
            except Exception as e:
                return JsonResponse({'error': str(e)})
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})
        return super().form_invalid(form)


# class LeadershiproleDetailView(LoginRequiredMixin, DetailView):
class LeadershiproleDetailView(DetailView):
    model = Leadershiprole
    template_name = 'lookup/snippets/detail/leadershiprole.html'


# class LeadershiproleDeleteView(LoginRequiredMixin, DeleteView):
class LeadershiproleDeleteView(DeleteView):
    model = Leadershiprole

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'LEADERSHIPROLE has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'LEADERSHIPROLE could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this LEADERSHIPROLE has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)



class LeadershiproleTabularCreateView(CreateView):
    model = Leadershiprole
    form_class = LeadershiproleForm
    template_name = 'main/formset_create.html'

    def get_context_data(self, **kwargs):
        context = super(LeadershiproleTabularCreateView, self).get_context_data(**kwargs)

        if self.request.method == 'POST' and self.request.is_ajax():
            context['formset'] = LeadershiproleFormSet(self.request.POST)
            context['formset'].full_clean()
        else:
            context['formset'] = LeadershiproleFormSet(queryset=Leadershiprole.objects.none())

        context['ref'] = None
        context['reverse'] = reverse_lazy('global_setup:lookup:leadershiprole_create')
        context['title'] = 'Leadershiproles'
        context['form_id'] = 'leadershiprole-create-form'
        context['button_id'] = 'btn-leadershiprole-save'
        context['button_close'] = 'btn-leadershiprole-create-close'
        context['total_forms'] = 1
        context['total_columns'] = 2

        context['formset_columns'] = [
            {
                'name': 'col1',
                'caption': 'Name',
                'type': 'text',
                'width': "50%",
                'class': '',
                'template': ''
            },
            {
                'name': 'col2',
                'caption': 'Jina',
                'type': 'text',
                'width': "50%",
                'class': '',
                'template': ''
            }
        ]
        context['prefix'] = 'leadershiprole_set'

        return context

    def post(self, request, *args, **kwargs):
        formset = LeadershiproleFormSet(request.POST)
        if formset.is_valid():
            return self.form_valid(formset)
        else:
            return HttpResponseRedirect('/')
            # return self.form_invalid(formset)

    def form_valid(self, formset):
        subform = formset.save(commit=False)
        with transaction.atomic():
            try:
                if formset.is_valid():
                    formset.save()
                    return JsonResponse({'success': 'LEADERSHIPROLE has been created successfully'})
                else:
                    response = {'formset_error': subform.errors}
                    return render(self.request, self.template_name, context={'formset': subform})

            except Exception as e:
                return JsonResponse({'error': f'{e}'})

    def form_invalid(self, formset):
        return self.render_to_response(self.get_context_data(formset=formset))

