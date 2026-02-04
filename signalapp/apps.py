from django.apps import AppConfig

class SyncappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'signalapp'

    def ready(self):
        import signalapp.signals
        print("Signalapp ready() called")
