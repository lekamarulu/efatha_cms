from django.contrib import admin
from .models import (
    Member,
    MemberBranch,
    MemberBranchChurchPosition,
    MemberBranchDepartmentLeadership,
    MemberBranchMinistry,
    MemberEducation,
    MemberOccupation,
    AttendanceService,
    AttendanceRecord,
)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'full_name', 'gender', 'email', 'phone_number', 'date_of_birth']
    search_fields = ['member_ref', 'full_name', 'email', 'phone_number']
    list_filter = ['gender', 'marital_status_id', 'water_baptised', 'holy_spirit_baptised']
    ordering = ['-id']


@admin.register(MemberBranch)
class MemberBranchAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'branch_ref', 'start_date', 'end_date', 'church_zone', 'church_cell']
    search_fields = ['member_ref', 'branch_ref']
    list_filter = ['branch', 'start_date']
    ordering = ['-id']


@admin.register(MemberBranchChurchPosition)
class MemberBranchChurchPositionAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'branch_ref', 'position', 'start_date', 'end_date', 'is_active']
    search_fields = ['member_ref', 'branch_ref']
    list_filter = ['position', 'is_active', 'start_date']
    ordering = ['-id']


@admin.register(MemberBranchDepartmentLeadership)
class MemberBranchDepartmentLeadershipAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'branch_ref', 'department_ref', 'leadership_role', 'start_date', 'end_date', 'is_active']
    search_fields = ['member_ref', 'branch_ref', 'department_ref']
    list_filter = ['department', 'leadership_role', 'is_active', 'start_date']
    ordering = ['-id']


@admin.register(MemberBranchMinistry)
class MemberBranchMinistryAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'branch_ref', 'ministry', 'start_date', 'end_date']
    search_fields = ['member_ref', 'branch_ref']
    list_filter = ['ministry', 'start_date']
    ordering = ['-id']


@admin.register(MemberEducation)
class MemberEducationAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'level_ref', 'institution_ref', 'status']
    search_fields = ['member_ref', 'level_ref']
    list_filter = ['education_level', 'status']
    ordering = ['-id']


@admin.register(MemberOccupation)
class MemberOccupationAdmin(admin.ModelAdmin):
    list_display = ['member_ref', 'occupation_type', 'company_name', 'specialisation']
    search_fields = ['member_ref', 'company_name', 'specialisation']
    list_filter = ['occupation_type']
    ordering = ['-id']


@admin.register(AttendanceService)
class AttendanceServiceAdmin(admin.ModelAdmin):
    list_display = ["service_date", "service_type", "preacher_name", "saved_male_count", "saved_female_count"]
    search_fields = ["service_type", "preacher_name", "branch_ref"]
    list_filter = ["service_type", "service_date"]
    ordering = ["-service_date", "-created_at"]


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ["member_ref", "service", "status", "check_in_time"]
    search_fields = ["member_ref", "member__full_name", "service__service_type", "service__preacher_name"]
    list_filter = ["status"]
    ordering = ["-recorded_at"]
