from django.apps import AppConfig

class GlobalSetupConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.global_setup'
    label = 'global_setup'