from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction, IntegrityError
from django.db.models import Q
from django.http import JsonResponse
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView
from django_datatables_view.base_datatable_view import BaseDatatableView

from global_setup.fixed_assets.forms.assetindex import AssetindexCreateForm, AssetindexUpdateForm
from main.models import Assetindex, Vwnextassetindexitemno, Assetsubcategory


# Asset Index
class AssetindexsListJson(LoginRequiredMixin, BaseDatatableView):
    model = Assetindex
    columns = ['autoref', 'itemno', 'photolink','itemdesc', 'assetcategory', 'subcategoryid','assetsubcategory', 'hasserialno', 'status',
               'picture_link', '']

    def filter_queryset(self, qs):
        search = self.request.GET.get('search[value]', None)
        if search:
            qs = qs.filter(
                Q(itemno__icontains=search) | \
                Q(itemdesc__icontains=search) | \
                Q(assetcategory__categoryid__icontains=search) | \
                Q(subcategoryid__icontains=search) | \
                Q(status__icontains=search)
            )

        category = self.request.GET.get('category', None)
        if category:
            qs = qs.filter(assetcategory__categoryid=category, )

        subcategory = self.request.GET.get('subcategory', None)
        if subcategory:
            qs = qs.filter(subcategoryid=subcategory, )

        return qs


class AssetindexCreateView(LoginRequiredMixin, CreateView):
    form_class = AssetindexCreateForm
    template_name = 'fixed_assets/shared/create_form.html'

    def get_context_data(self, **kwargs):
        context = super(AssetindexCreateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Index'
        context['objectname'] = 'assetindex'
        return context

    def get_initial(self):
        initial = super(AssetindexCreateView, self).get_initial()
        # initial['itemno'] = Vwnextassetindexitemno.objects.all().first().nextitemno

        return initial

    # add form calling arguments on request
    def get_form_kwargs(self):
        kwargs = super(AssetindexCreateView, self).get_form_kwargs()
        category = self.request.GET.get('category')
        subcategory = self.request.GET.get('subcategory')
        kwargs.update({
            'request': self.request,
            'category': category,
            'subcategory': subcategory,
        })

        return kwargs

    def form_valid(self, form):
        data = form.cleaned_data
        if self.request.is_ajax() and self.request.method == 'POST':
            try:
                with transaction.atomic():
                    doc = self.request.FILES.getlist('doc')
                    assetindex_fm = form.save(commit=False)
                    assetindex_fm.itemno = Vwnextassetindexitemno.objects.all().first().nextitemno

                    if doc:
                        assetindex_fm.photolink = doc[0]

                    assetindex_fm.save()

                    if assetindex_fm:
                        return JsonResponse({'success': 'Assetindex saved successfully'})

                    else:
                        return JsonResponse({'error': 'Assetindex could not be saved'})
            except:
                return JsonResponse({'error': 'Something went wrong while saving Assetindex,'
                                              ' Please try again!'})

    def form_invalid(self, form):
        if self.request.is_ajax():
            errors = [v[0].__str__() for k, v in form.errors.items()]
            return JsonResponse({'error': errors})


class AssetindexUpdateView(LoginRequiredMixin, UpdateView):
    model = Assetindex
    form_class = AssetindexUpdateForm
    template_name = 'fixed_assets/shared/edit_form.html'

    def get_initial(self):
        initial = super(AssetindexUpdateView, self).get_initial()
        initial['subcategoryid'] = self.object.subcategoryid

    def get_context_data(self, **kwargs):
        context = super(AssetindexUpdateView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Index'
        context['objectname'] = 'assetindex'
        return context

    def form_invalid(self, form):
        if self.request.is_ajax():
            return JsonResponse({'error': form.errors.as_json()})

    def form_valid(self, form):
        if self.request.is_ajax():
            with transaction.atomic():
                doc = self.request.FILES.getlist('doc')
                if doc:
                    form.photolink = doc[0]

                assetindex = form.save()
                if assetindex:
                    response = {'success': 'Assetindex has been updated successfully'}
                else:
                    response = {'error': 'Assetindex could not be updated'}
            return JsonResponse(response)


class AssetindexDetailView(LoginRequiredMixin, DetailView):
    model = Assetindex
    template_name = 'fixed_assets/snippets/assetindex/detail.html'

    def get_context_data(self, **kwargs):
        context = super(AssetindexDetailView, self).get_context_data(**kwargs)
        context['formname'] = 'Asset Index'
        context['objectname'] = 'assetindex'
        qs = Assetsubcategory.objects.get(
            assetcategory__categoryid=self.object.assetcategory.categoryid,
            subcategoryid=self.object.subcategoryid)

        context['assetsubcategory'] = qs

        return context


class AssetindexDeleteView(LoginRequiredMixin, DeleteView):
    model = Assetindex

    def get(self, request, *args, **kwargs):
        with transaction.atomic():
            try:
                object = self.get_object()
                if object.delete():
                    response = {
                        'success': 'Assetindex has been deleted successfully',
                    }
                else:
                    response = {
                        'error': 'Assetindex could not be deleted',
                    }
            except IntegrityError:
                response = {
                    'error': 'Deleting this Assetindex has been restricted. Please contact your administrator',
                }
            return JsonResponse(response)


def next_assetindex(request):
    max_assetindexno = Assetindex.objects.all().order_by('-itemno').first()

    if max_assetindexno is None:
        max_assetindexno = 0

    max_assetindexno = max_assetindexno + 1
    return max_assetindexno
