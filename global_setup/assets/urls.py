from django.urls import path, include

from global_setup.defaults.views import DefaultsView

urlpatterns = [
    path('<str:pk>', LookupView.as_view(), name='index'),
]
