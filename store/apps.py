from django.apps import AppConfig


class StoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "store"

    _loaded = False

    def ready(self):

        if StoreConfig._loaded:
            return

        StoreConfig._loaded = True

        from .recovery import recover_index

        recover_index()