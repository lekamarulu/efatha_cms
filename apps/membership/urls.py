from django.urls import path

from .views import (
    MembershipIndexView,
    BranchCellOptionsView,
    MemberListView,
    MemberDetailView,
    MemberCreateView,
    MemberUpdateView,
    MemberDeleteView,
    MemberBranchCreateView,
    MemberEducationCreateView,
    MemberOccupationCreateView,
    AttendanceServiceListView,
    AttendanceServiceCreateView,
    AttendanceServiceUpdateView,
    AttendanceServiceDetailView,
    AttendanceRecordCreateView,
    AttendanceRecordUpdateView,
    AttendanceRecordDeleteView,
)

app_name = 'membership'

urlpatterns = [
    # Membership dashboard
    path('', MembershipIndexView.as_view(), name='index'),

    # Member CRUD
    path("members/branch-cells/options/", BranchCellOptionsView.as_view(), name="branch-cell-options"),
    path('members/', MemberListView.as_view(), name='member-list'),
    path('members/create/', MemberCreateView.as_view(), name='member-create'),
    path('members/<uuid:pk>/', MemberDetailView.as_view(), name='member-detail'),
    path('members/<uuid:pk>/edit/', MemberUpdateView.as_view(), name='member-edit'),
    path('members/<uuid:pk>/delete/', MemberDeleteView.as_view(), name='member-delete'),

    # Member Branch
    path('members/<uuid:member_id>/branches/create/', MemberBranchCreateView.as_view(), name='member-branch-create'),

    # Member Education
    path('members/<uuid:member_id>/education/create/', MemberEducationCreateView.as_view(), name='member-education-create'),

    # Member Occupation
    path('members/<uuid:member_id>/occupation/create/', MemberOccupationCreateView.as_view(), name='member-occupation-create'),

    # Attendance per Service
    path("attendance/services/", AttendanceServiceListView.as_view(), name="attendance-service-list"),
    path("attendance/services/create/", AttendanceServiceCreateView.as_view(), name="attendance-service-create"),
    path("attendance/services/<uuid:pk>/edit/", AttendanceServiceUpdateView.as_view(), name="attendance-service-edit"),
    path("attendance/services/<uuid:pk>/", AttendanceServiceDetailView.as_view(), name="attendance-service-detail"),
    path(
        "attendance/services/<uuid:service_id>/records/create/",
        AttendanceRecordCreateView.as_view(),
        name="attendance-record-create",
    ),
    path("attendance/records/<uuid:pk>/edit/", AttendanceRecordUpdateView.as_view(), name="attendance-record-edit"),
    path("attendance/records/<uuid:pk>/delete/", AttendanceRecordDeleteView.as_view(), name="attendance-record-delete"),
]
