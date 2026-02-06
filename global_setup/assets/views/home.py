from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from main.models import Companyregion, Site, Assetcategory, Sitelocation, Assetsubcategory, Assetindex


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'fixed_assets/index.html'

    def get_context_data(self, *args, **kwargs):
        context = super(HomeView, self).get_context_data(**kwargs)
        # context['site_create_form'] = SiteCreateForm
        context['module'] = 'Global Setup'
        context['sub_module'] = 'Fixed Assets'
        context['fixed_assets'] = 'active'
        context['companyregions'] = Companyregion.objects.filter(userregion__userid=self.request.user)
        context['sites'] = Site.objects.filter(companyregion__userregion__userid=self.request.user)
        context['sitelocations'] = Sitelocation.objects.filter(autoref=None)
        context['assetcategories'] = Assetcategory.objects.all()
        context['assetsubcategories'] = Assetsubcategory.objects.all()
        context['assetindexs'] = Assetindex.objects.all()
        context['sites_setup'] = 'active'

        return context
