from django.contrib import admin

from .models import Mascota, Perfil


class PerfilAdmin(admin.ModelAdmin):
    # Reemplaza "barrio" por el nombre real del campo en tu modelo Perfil
    list_display = ("usuario", "telefono")
    search_fields = ("usuario__username", "telefono")


class MascotaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "especie", "raza", "edad_anios", "propietario")
    list_filter = ("especie",)
    search_fields = ("nombre", "propietario__username")


admin.site.register(Perfil, PerfilAdmin)
admin.site.register(Mascota, MascotaAdmin)