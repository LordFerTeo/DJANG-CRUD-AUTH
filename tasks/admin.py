from django.contrib import admin
from .models import Task


class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ("created",)
    list_display = ("title", "user", "important", "created", "datecompleted")
    list_filter = ("important", "user", "datecompleted")
    search_fields = ("title", "description", "user__username")
    ordering = ("-created",)


admin.site.site_header = "Panel Administrativo - Django CRUD Auth"
admin.site.site_title = "Admin Tareas"
admin.site.index_title = "Gestión de Usuarios y Tareas"
admin.site.register(Task, TaskAdmin)
