from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from core.views import AssetIndexView, DashboardView


urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/", include(("apps.auth.urls", "auth"), namespace="auth")),
    path("membership/", include(("apps.membership.urls", "membership"), namespace="membership")),
    path("finance/", include(("apps.finance.urls", "finance"), namespace="finance")),
    path("settings/", include(("apps.global_setup.urls", "global_setup"), namespace="global_setup")),
    path("assets/", AssetIndexView.as_view(), name="asset-index"),
    path("", DashboardView.as_view(), name="index"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

admin.site.site_header = "CHUMS Admin"
admin.site.site_title = "CHUMS Admin Portal"
admin.site.index_title = "Welcome to CHUMS Admin Portal"
