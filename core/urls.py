"""core URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

# from decorator_include import decorator_include
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.urls import path, include, re_path
from django.views.generic import TemplateView

from core import settings
from core.settings import MEDIA_URL, STATIC_URL, MEDIA_ROOT, STATIC_ROOT
from main.views import SwitchboardView


def module_access(group):
    def check(user):
        if user.groups.filter(name=group).exists():
            return True
        else:
            raise PermissionDenied('You are not authorized to access this Module')

    return user_passes_test(check)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('django.contrib.auth.urls')),
    # path('', lambda request: redirect('auth/login/', permanent=False)),
    # path('switchboard/', SwitchboardView.as_view(), name='switchboard'),
    path('', SwitchboardView.as_view(), name='switchboard'),
    path(
        'global_setup/',
        include(('global_setup.urls', 'global_setup'), namespace='global_setup')
    )
    # path('legal/',
    #      decorator_include([login_required, module_access('legal')], ('legal.urls', 'legal'), namespace='legal')),
    # path('pmis/', decorator_include([login_required, module_access('pmis')], ('pmis.urls', 'pmis'), namespace='pmis')),
    # path('hrmis/',
    #      decorator_include([login_required, module_access('hrmis')], ('hrmis.urls', 'hrmis'), namespace='hrmis')),
    # path('budget/',
    #      decorator_include([login_required, module_access('budget')], ('budget.urls', 'budget'), namespace='budget')),
    # path('revenue/', decorator_include([login_required, module_access('revenue')], ('revenue.urls', 'revenue'),
    #                                    namespace='revenue')),
    # path('expenditure/',
    #      decorator_include([login_required, module_access('expenditure')], ('expenditure.urls', 'expenditure'),
    #                        namespace='expenditure')),
    # path('fleet/',
    #      decorator_include([login_required, module_access('fleet')], ('fleet.urls', 'fleet'), namespace='fleet')),
    # path('cpa-csr/', decorator_include([login_required, module_access('cpa_csr')], ('cpa_csr.urls', 'cpa_csr'),
    #                                    namespace='cpa_csr')),
    # path('administration/',
    #      decorator_include([login_required, module_access('administration')], ('administration.urls', 'administration'),
    #                        namespace='administration')),
    # path('fixed_assets/',
    #      decorator_include([login_required, module_access('fixed_assets')], ('fixed_assets.urls', 'fixed_assets'),
    #                        namespace='fixed_assets')),
    # path('project/', decorator_include([login_required, module_access('project')], ('project.urls', 'project.urls'),
    #                                    namespace='project')),
    # path('dg_dashboard/',
    #      decorator_include([login_required, module_access('dg_dashboard')], ('dg_dashboard.urls', 'dg_dashboard'),
    #                        namespace='dg_dashboard')),
    # path('global_setup/',
    #      decorator_include([login_required, module_access('global_setup')], ('global_setup.urls', 'global_setup'),
    #                        namespace='global_setup')),
    # path('procurement/',
    #      decorator_include([login_required, module_access('procurement')], ('procurement.urls', 'procurement'),
    #                        namespace='procurement')),
    # path('payroll/', decorator_include([login_required, module_access('payroll')], ('payroll.urls', 'payroll'),
    #                                    namespace='payroll')),
    # path('helpdesk/', decorator_include([login_required, module_access('helpdesk')], ('helpdesk.urls', 'helpdesk'),
    #                                     namespace='helpdesk')),
    # path('final_accounts/', decorator_include([login_required, module_access('final_accounts')], ('final_accounts.urls',
    #                                                                                               'final_accounts'),
    #                                           namespace='final_accounts')),
    # path('treasury/', decorator_include([login_required, module_access('treasury')], ('treasury.urls', 'treasury'),
    #                                     namespace='treasury')),
    # path('business_development/', decorator_include([login_required, module_access('business_development')], ('business_development.urls', 'business_development'),
    #                                     namespace='business_development')),
    # path('audit/',
    #      decorator_include([login_required, module_access('audit')], ('audit.urls', 'audit'), namespace='audit')),
    # path('sales_marketing/', decorator_include([login_required, module_access('sales_marketing')],
    #                                            ('sales_marketing.urls', 'sales_marketing'),
    #                                            namespace='sales_marketing')),
    # path('mancom/',
    #      decorator_include([login_required, module_access('mancom')], ('mancom.urls', 'mancom'), namespace='mancom')),
    # path('pdf_viewer/', TemplateView.as_view(template_name='viewer.html'), name='pdf_viewer'),
    # path('self_service/',
    #      decorator_include([login_required, module_access('self_service')], ('self_service.urls', 'self_service'),
    #                        namespace='self_service')),
    # path('visitors/', decorator_include([login_required, module_access('visitors')], ('visitors.urls', 'visitors'),
    # namespace='visitors')),
]
urlpatterns += static(MEDIA_URL, document_root=MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(STATIC_URL, document_root=STATIC_ROOT)

if 'rosetta' in settings.INSTALLED_APPS:
    urlpatterns += [
        re_path(r'^translation/', include('rosetta.urls'))
    ]

admin.site.site_header = "CHUMS Admin"
admin.site.site_title = "CHUMS Admin Portal"
admin.site.index_title = "Welcome to CHUMS Admin Portal"

# from django.contrib import admin
# from django.urls import path, include
# from drf_spectacular.views import (
#     SpectacularAPIView,
#     SpectacularRedocView,
#     SpectacularSwaggerView,
# )
#
# urlpatterns = [
#     path('admin/', admin.site.urls),
#
#     # Grouped and ordered endpoints
#     path('api/lookups/', include('api.urls.lookups')),      # 1. Lookups
#     path('api/members/', include('api.urls.members')),      # 2. Members
#     path('api/finance/', include('api.urls.finance')),      # 3. Finance
#     path('api/assets/', include('api.urls.assets')),        # 4. Assets
#
#     # DRF-Spectacular schema & docs
#     path('api/schema/', include([
#         path('', SpectacularAPIView.as_view(), name='schema'),
#         path('swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
#         path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
#     ])),
# ]
#
# #
# # #
# # #
# # #
# # #
# # # # URL configuration for core project.
# # # #
# # # # The `urlpatterns` list routes URLs to  For more information please see:
# # # #     https://docs.djangoproject.com/en/5.2/topics/http/urls/
# # # # Examples:
# # # # Function views
# # # #     1. Add an import:  from my_app import views
# # # #     2. Add a URL to urlpatterns:  path('', home, name='home')
# # # # Class-based views
# # # #     1. Add an import:  from other_app.views import Home
# # # #     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# # # # Including another URLconf
# # # #     1. Import the include() function: from django.urls import include, path
# # # #     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# # # # """
# # #
# # # from django.contrib import admin
# # # from django.urls import path, include
# # # from drf_spectacular.views import (
# # #     SpectacularAPIView,
# # #     SpectacularRedocView,
# # #     SpectacularSwaggerView,
# # # )
# # #
# # # urlpatterns = [
# # #
# # #     path('admin/', admin.site.urls),
# # #
# # #     # ---- Grouped API Routes ----
# # #     path('api/lookups/', include('api.urls.lookups')),
# # #     path('api/members/', include('api.urls.members')),
# # #     path('api/finance/', include('api.urls.finance')),
# # #     path('api/assets/', include('api.urls.assets')),
# # #
# # #
# # #     # ---- Swagger / OpenAPI ----
# # #     path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
# # #     path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
# # #     path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
# # # ]
# # #
# # #
# # # # from django.contrib import admin
# # # # from django.urls import path
# # # #
# # # #
# # # # from django.urls import path, include
# # # # from rest_framework.routers import DefaultRouter
# # # # from drf_spectacular.views import (
# # # #     SpectacularAPIView,
# # # #     SpectacularRedocView,
# # # #     SpectacularSwaggerView,
# # # # )
# # # #
# # # #
# # # #
# # # # from api.views import (
# # # #     RegionViewSet, BranchViewSet, BranchCellViewSet, DefaultInfoViewSet,
# # # #     DenominationViewSet, DepartmentViewSet, EducationLevelViewSet, HousingStatusViewSet,
# # # #     InstitutionViewSet, LeadershipRoleViewSet, MaritalStatusViewSet, MembershipLevelViewSet,
# # # #     MinistryViewSet, OccupationTypeViewSet, PositionViewSet, ReligionViewSet, SkillViewSet
# # # # )
# # # #
# # # # from api.views import (
# # # #     MemberViewSet,
# # # #     MemberBranchViewSet, MemberBranchChurchPositionViewSet, MemberBranchDepartmentLeadershipViewSet,
# # # #     MemberBranchMinistryViewSet, MemberEducationViewSet, MemberOccupationViewSet
# # # # )
# # # #
# # # # from api.views import (
# # # #     LocationViewSet,
# # # #     AssetCategoryViewSet,
# # # #     AssetSubcategoryViewSet,
# # # #     AssetIndexViewSet,
# # # #     AssetViewSet,
# # # #     AssetLocationViewSet,
# # # #     AssetMovementViewSet,
# # # # )
# # # #
# # # #
# # # # from api.views import (
# # # #     FinancialYearViewSet, PaymentMethodViewSet, AccountCategoryViewSet, AccountSubcategoryViewSet,
# # # #     ProfitCostCenterViewSet, AccountViewSet, AccountBalanceViewSet, AccountJournalHeaderViewSet,
# # # #     AccountJournalDetailViewSet
# # # # )
# # # #
# # # # # 1. Initialize DefaultRouter for REST API endpoints
# # # # router = DefaultRouter()
# # # # router.register(r'regions', RegionViewSet)
# # # # router.register(r'branches', BranchViewSet)
# # # # router.register(r'branch-cells', BranchCellViewSet)
# # # # router.register(r'default-info', DefaultInfoViewSet)
# # # # router.register(r'denominations', DenominationViewSet)
# # # # router.register(r'departments', DepartmentViewSet)
# # # # router.register(r'education-levels', EducationLevelViewSet)
# # # # router.register(r'housing-statuses', HousingStatusViewSet)
# # # # router.register(r'institutions', InstitutionViewSet)
# # # # router.register(r'leadership-roles', LeadershipRoleViewSet)
# # # # router.register(r'marital-statuses', MaritalStatusViewSet)
# # # # router.register(r'membership-levels', MembershipLevelViewSet)
# # # # router.register(r'ministries', MinistryViewSet)
# # # # router.register(r'occupation-types', OccupationTypeViewSet)
# # # # router.register(r'positions', PositionViewSet)
# # # # router.register(r'religions', ReligionViewSet)
# # # # router.register(r'skills', SkillViewSet)
# # # #
# # # # router.register(r'members', MemberViewSet)
# # # # router.register(r'member-branches', MemberBranchViewSet)
# # # # router.register(r'member-positions', MemberBranchChurchPositionViewSet)
# # # # router.register(r'member-department-leaderships', MemberBranchDepartmentLeadershipViewSet)
# # # # router.register(r'member-ministries', MemberBranchMinistryViewSet)
# # # # router.register(r'member-education', MemberEducationViewSet)
# # # # router.register(r'member-occupations', MemberOccupationViewSet)
# # # #
# # # # router.register(r'locations', LocationViewSet)
# # # # router.register(r'asset-categories', AssetCategoryViewSet)
# # # # router.register(r'asset-subcategories', AssetSubcategoryViewSet)
# # # # router.register(r'asset-indices', AssetIndexViewSet)
# # # # router.register(r'assets', AssetViewSet)
# # # # router.register(r'asset-locations', AssetLocationViewSet)
# # # # router.register(r'asset-movements', AssetMovementViewSet)
# # # # #
# # # # # #FINANCES
# # # # router.register(r'financial-years', FinancialYearViewSet)
# # # # router.register(r'payment-methods', PaymentMethodViewSet)
# # # # router.register(r'account-categories', AccountCategoryViewSet)
# # # # router.register(r'account-subcategories', AccountSubcategoryViewSet)
# # # # router.register(r'profit-cost-centers', ProfitCostCenterViewSet)
# # # # router.register(r'accounts', AccountViewSet)
# # # # router.register(r'account-balances', AccountBalanceViewSet)
# # # # router.register(r'account-journal-headers', AccountJournalHeaderViewSet)
# # # # router.register(r'account-journal-details', AccountJournalDetailViewSet)
# # # #
# # # # # 2. Define urlpatterns including the router and the documentation paths
# # # # urlpatterns = [
# # # #     path('admin/', admin.site.urls),
# # # #
# # # #     # API endpoints handled by DefaultRouter
# # # #     path('api/', include(router.urls)),
# # # #
# # # #     # ----------------------------------------------------
# # # #     # DRF-Spectacular (OpenAPI/Swagger) Documentation Paths
# # # #     # ----------------------------------------------------
# # # #
# # # #     # Serves the OpenAPI schema file (YAML/JSON)
# # # #     path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
# # # #
# # # #     # Serves the Swagger UI - uses the 'schema' path above as its source
# # # #     path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
# # # #
# # # #     # Serves the ReDoc UI (alternative documentation view)
# # # #     path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
# # # # ]