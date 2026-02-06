from django.urls import path

from global_setup.lookup.views.branch import BranchesListJson, BranchCreateView, BranchDetailView, BranchUpdateView, \
    BranchDeleteView
from global_setup.lookup.views.branchcell import BranchcellCreateView, BranchcellDeleteView, BranchcellUpdateView, \
    BranchcellDetailView, BranchcellsListJson
from global_setup.lookup.views.educationlevel import EducationlevelsListJson, EducationlevelCreateView, \
    EducationlevelDetailView, EducationlevelUpdateView, EducationlevelDeleteView
from global_setup.lookup.views.home import HomeView
from global_setup.lookup.views.department import DepartmentsListJson, DepartmentCreateView, DepartmentDetailView, \
    DepartmentUpdateView, \
    DepartmentDeleteView
from global_setup.lookup.views.leadershiprole import LeadershiprolesListJson, LeadershiproleCreateView, \
    LeadershiproleDetailView, LeadershiproleUpdateView, LeadershiproleDeleteView
from global_setup.lookup.views.membershiplevel import MembershiplevelsListJson, MembershiplevelCreateView, \
    MembershiplevelDetailView, MembershiplevelUpdateView, MembershiplevelDeleteView
from global_setup.lookup.views.ministry import MinistriesListJson, MinistryCreateView, MinistryDetailView, \
    MinistryUpdateView, MinistryDeleteView
from global_setup.lookup.views.occupationtype import OccupationtypesListJson, OccupationtypeCreateView, \
    OccupationtypeDetailView, OccupationtypeUpdateView, OccupationtypeDeleteView
from global_setup.lookup.views.position import PositionsListJson, PositionCreateView, PositionDetailView, \
    PositionUpdateView, PositionDeleteView
from global_setup.lookup.views.region import RegionsListJson, RegionCreateView, RegionDetailView, RegionUpdateView, \
    RegionDeleteView
from global_setup.lookup.views.skill import SkillsListJson, SkillCreateView, SkillDetailView, SkillUpdateView, \
    SkillDeleteView

urlpatterns = [
    path('', HomeView.as_view(), name='index'),

    path('regions/dt/list', RegionsListJson.as_view(), name='dt_regions_list_json'),
    path('region/create', RegionCreateView.as_view(), name='region_create'),
    path('region/detail/<uuid:pk>', RegionDetailView.as_view(), name='region_detail'),
    path('region/update/<uuid:pk>', RegionUpdateView.as_view(), name='region_update'),
    path('region/delete/<uuid:pk>', RegionDeleteView.as_view(), name='region_delete'),

    path('branches/dt/list', BranchesListJson.as_view(), name='dt_branches_list_json'),
    path('branch/create', BranchCreateView.as_view(), name='branch_create'),
    path('branch/detail/<uuid:pk>', BranchDetailView.as_view(), name='branch_detail'),
    path('branch/update/<uuid:pk>', BranchUpdateView.as_view(), name='branch_update'),
    path('branch/delete/<uuid:pk>', BranchDeleteView.as_view(), name='branch_delete'),


    path('branchcells/dt/list', BranchcellsListJson.as_view(), name='dt_branchcells_list_json'),
    path('branchcell/create', BranchcellCreateView.as_view(), name='branchcell_create'),
    path('branchcell/detail/<uuid:pk>', BranchcellDetailView.as_view(), name='branchcell_detail'),
    path('branchcell/update/<uuid:pk>', BranchcellUpdateView.as_view(), name='branchcell_update'),
    path('branchcell/delete/<uuid:pk>', BranchcellDeleteView.as_view(), name='branchcell_delete'),

    path('departments/dt/list', DepartmentsListJson.as_view(), name='dt_departments_list_json'),
    path('department/create', DepartmentCreateView.as_view(), name='department_create'),
    path('department/detail/<uuid:pk>', DepartmentDetailView.as_view(), name='department_detail'),
    path('department/update/<uuid:pk>', DepartmentUpdateView.as_view(), name='department_update'),
    path('department/delete/<uuid:pk>', DepartmentDeleteView.as_view(), name='department_delete'),

    path('ministries/dt/list', MinistriesListJson.as_view(), name='dt_ministries_list_json'),
    path('ministry/create', MinistryCreateView.as_view(), name='ministry_create'),
    path('ministry/detail/<uuid:pk>', MinistryDetailView.as_view(), name='ministry_detail'),
    path('ministry/update/<uuid:pk>', MinistryUpdateView.as_view(), name='ministry_update'),
    path('ministry/delete/<uuid:pk>', MinistryDeleteView.as_view(), name='ministry_delete'),

    path('positions/dt/list', PositionsListJson.as_view(), name='dt_positions_list_json'),
    path('position/create', PositionCreateView.as_view(), name='position_create'),
    path('position/detail/<uuid:pk>', PositionDetailView.as_view(), name='position_detail'),
    path('position/update/<uuid:pk>', PositionUpdateView.as_view(), name='position_update'),
    path('position/delete/<uuid:pk>', PositionDeleteView.as_view(), name='position_delete'),

    path('membershiplevels/dt/list', MembershiplevelsListJson.as_view(), name='dt_membershiplevels_list_json'),
    path('membershiplevel/create', MembershiplevelCreateView.as_view(), name='membershiplevel_create'),
    path('membershiplevel/detail/<uuid:pk>', MembershiplevelDetailView.as_view(), name='membershiplevel_detail'),
    path('membershiplevel/update/<uuid:pk>', MembershiplevelUpdateView.as_view(), name='membershiplevel_update'),
    path('membershiplevel/delete/<uuid:pk>', MembershiplevelDeleteView.as_view(), name='membershiplevel_delete'),

    path('occupationtypes/dt/list', OccupationtypesListJson.as_view(), name='dt_occupationtypes_list_json'),
    path('occupationtype/create', OccupationtypeCreateView.as_view(), name='occupationtype_create'),
    path('occupationtype/detail/<uuid:pk>', OccupationtypeDetailView.as_view(), name='occupationtype_detail'),
    path('occupationtype/update/<uuid:pk>', OccupationtypeUpdateView.as_view(), name='occupationtype_update'),
    path('occupationtype/delete/<uuid:pk>', OccupationtypeDeleteView.as_view(), name='occupationtype_delete'),

    path('skills/dt/list', SkillsListJson.as_view(), name='dt_skills_list_json'),
    path('skill/create', SkillCreateView.as_view(), name='skill_create'),
    path('skill/detail/<uuid:pk>', SkillDetailView.as_view(), name='skill_detail'),
    path('skill/update/<uuid:pk>', SkillUpdateView.as_view(), name='skill_update'),
    path('skill/delete/<uuid:pk>', SkillDeleteView.as_view(), name='skill_delete'),

    path('educationlevels/dt/list', EducationlevelsListJson.as_view(), name='dt_educationlevels_list_json'),
    path('educationlevel/create', EducationlevelCreateView.as_view(), name='educationlevel_create'),
    path('educationlevel/detail/<uuid:pk>', EducationlevelDetailView.as_view(), name='educationlevel_detail'),
    path('educationlevel/update/<uuid:pk>', EducationlevelUpdateView.as_view(), name='educationlevel_update'),
    path('educationlevel/delete/<uuid:pk>', EducationlevelDeleteView.as_view(), name='educationlevel_delete'),

    path('leadershiproles/dt/list', LeadershiprolesListJson.as_view(), name='dt_leadershiproles_list_json'),
    path('leadershiprole/create', LeadershiproleCreateView.as_view(), name='leadershiprole_create'),
    path('leadershiprole/detail/<uuid:pk>', LeadershiproleDetailView.as_view(), name='leadershiprole_detail'),
    path('leadershiprole/update/<uuid:pk>', LeadershiproleUpdateView.as_view(), name='leadershiprole_update'),
    path('leadershiprole/delete/<uuid:pk>', LeadershiproleDeleteView.as_view(), name='leadershiprole_delete'),

]
