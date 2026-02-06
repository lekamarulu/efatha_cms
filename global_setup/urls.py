from django.urls import path, include


urlpatterns = [
    path('lookup/', include(('global_setup.lookup.urls', 'global_setup.lookup'), namespace='lookup')),
    path('membership/', include(('global_setup.membership.urls', 'global_setup.membership'), namespace='membership')),
    # path('finance/', include(('global_setup.finance.urls', 'global_setup.finance'), namespace='finance')),
    # path('assets/',include(('global_setup.asset.urls', 'global_setup.asset'), namespace='assets')),

]
