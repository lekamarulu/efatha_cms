from django.urls import path

from .views import (
    AccountListView,
    DonorCreateView,
    DonorDeleteView,
    DonorListView,
    DonorUpdateView,
    FinanceIndexView,
    JournalListView,
    PledgeCreateView,
    PledgeDeleteView,
    PledgeListView,
    PledgeUpdateView,
    ProjectCreateView,
    ProjectDeleteView,
    ProjectListView,
    ProjectUpdateView,
)

app_name = "finance"

urlpatterns = [
    path("", FinanceIndexView.as_view(), name="index"),
    path("accounts/", AccountListView.as_view(), name="account-list"),
    path("journals/", JournalListView.as_view(), name="journal-list"),
    path("donors/", DonorListView.as_view(), name="donor-list"),
    path("donors/create/", DonorCreateView.as_view(), name="donor-create"),
    path("donors/<uuid:pk>/edit/", DonorUpdateView.as_view(), name="donor-edit"),
    path("donors/<uuid:pk>/delete/", DonorDeleteView.as_view(), name="donor-delete"),
    path("projects/", ProjectListView.as_view(), name="project-list"),
    path("projects/create/", ProjectCreateView.as_view(), name="project-create"),
    path("projects/<uuid:pk>/edit/", ProjectUpdateView.as_view(), name="project-edit"),
    path("projects/<uuid:pk>/delete/", ProjectDeleteView.as_view(), name="project-delete"),
    path("pledges/", PledgeListView.as_view(), name="pledge-list"),
    path("pledges/create/", PledgeCreateView.as_view(), name="pledge-create"),
    path("pledges/<uuid:pk>/edit/", PledgeUpdateView.as_view(), name="pledge-edit"),
    path("pledges/<uuid:pk>/delete/", PledgeDeleteView.as_view(), name="pledge-delete"),
]
