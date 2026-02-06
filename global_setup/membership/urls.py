from django.urls import path, include

from global_setup.membership.views import HomeView

urlpatterns = [
    path('', HomeView.as_view(), name='index'),
]
