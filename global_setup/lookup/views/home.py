from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from global_setup.models import Region


# class HomeView(LoginRequiredMixin, TemplateView):
class HomeView(TemplateView):
    template_name = 'lookup/index.html'

    def get_context_data(self, *args, **kwargs):
        context = super(HomeView, self).get_context_data(**kwargs)
        context['module'] = 'Global Setup'
        context['sub_module'] = 'General Lookup'
        context['lookup'] = 'active'
        context['lookup_setup'] = 'active'
        context['regions'] = Region.objects.all()

        return context

