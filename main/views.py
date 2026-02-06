from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
from django.views.generic import TemplateView
#
# # inline imports added by Leonidas
# from .models import *
# from .forms import *
# from django.views.generic.edit import CreateView, UpdateView
# from django.urls import reverse_lazy
# from django.db import transaction
# # end of inline imports
from django.shortcuts import redirect
from django.views.generic import TemplateView

class SwitchboardView(TemplateView):
    template_name = 'main/switchboard.html'

    def dispatch(self, request, *args, **kwargs):
        # If user is logged in, redirect them to the main dashboard
        if request.user.is_authenticated:
            return redirect('dashboard')  # <-- change this to your main page name
        # Otherwise show the switchboard page
        return super().dispatch(request, *args, **kwargs)

# class SwitchboardView(LoginRequiredMixin, TemplateView):
#     template_name = 'main/switchboard.html'

