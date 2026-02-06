from django.urls import path, include

from global_setup.finance.views.home import HomeView

urlpatterns = [
    path('', HomeView.as_view(), name='index'),
]
