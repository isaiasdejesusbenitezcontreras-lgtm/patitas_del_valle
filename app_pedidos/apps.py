from django.apps import AppConfig


class AppPedidosConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "app_pedidos"

    def ready(self):
        # Si necesitas importar modelos o señales al iniciar, hazlo aquí dentro:
        # from . import models
        pass