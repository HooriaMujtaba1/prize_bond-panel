from django.apps import AppConfig

class AdministratorsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.administrators'

    def ready(self):
        import apps.administrators.signals
