from django.contrib import admin
from apps.global_setup.models import (
    Region, Branch, Branchcell, DefaultInfo, Denomination, Department,
    Educationlevel, HousingStatus, Institution, Leadershiprole, Maritalstatus,
    Membershiplevel, Ministry, Occupationtype, Position, Religion, Skill, Currency
)


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ['region_ref', 'name_lang1', 'name_lang2']
    search_fields = ['region_ref', 'name_lang1', 'name_lang2']
    list_filter = ['region_ref']


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['branch_ref', 'name_lang1', 'region', 'is_collection', 'date_created']
    search_fields = ['branch_ref', 'name_lang1']
    list_filter = ['is_collection', 'region', 'date_created']
    readonly_fields = ['id']


@admin.register(Branchcell)
class BranchcellAdmin(admin.ModelAdmin):
    list_display = ['branch_ref', 'cell_id', 'name_lang1', 'branch']
    search_fields = ['branch_ref', 'cell_id', 'name_lang1']
    list_filter = ['branch']


@admin.register(DefaultInfo)
class DefaultInfoAdmin(admin.ModelAdmin):
    list_display = ['church_abbr', 'church_name', 'system_currency', 'show_details']
    search_fields = ['church_abbr', 'church_name']
    list_filter = ['system_currency', 'show_details']


@admin.register(Denomination)
class DenominationAdmin(admin.ModelAdmin):
    list_display = ['denomination_ref', 'name_lang1', 'is_christian']
    search_fields = ['denomination_ref', 'name_lang1', 'name_lang2']
    list_filter = ['is_christian']


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['department_ref', 'name_lang1', 'leadership_type']
    search_fields = ['department_ref', 'name_lang1', 'name_lang2']
    list_filter = ['leadership_type']


@admin.register(Educationlevel)
class EducationlevelAdmin(admin.ModelAdmin):
    list_display = ['level_ref', 'name_lang1', 'name_lang2']
    search_fields = ['level_ref', 'name_lang1', 'name_lang2']


@admin.register(HousingStatus)
class HousingStatusAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Institution)
class InstitutionAdmin(admin.ModelAdmin):
    list_display = ['institution_ref', 'name_lang1', 'name_lang2']
    search_fields = ['institution_ref', 'name_lang1', 'name_lang2']


@admin.register(Leadershiprole)
class LeadershiproleAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Maritalstatus)
class MaritalstatusAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Membershiplevel)
class MembershiplevelAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Ministry)
class MinistryAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Occupationtype)
class OccupationtypeAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Religion)
class ReligionAdmin(admin.ModelAdmin):
    list_display = ['religion_ref', 'name_lang1', 'name_lang2']
    search_fields = ['religion_ref', 'name_lang1', 'name_lang2']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name_lang1', 'name_lang2']
    search_fields = ['name_lang1', 'name_lang2']


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ['currency_ref', 'name_lang1', 'is_local', 'created_at']
    search_fields = ['currency_ref', 'name_lang1', 'name_lang2']
    list_filter = ['is_local']
    readonly_fields = ['created_at', 'updated_at']
