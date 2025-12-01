"""
core/admin
"""
from django.contrib import admin
from .models import Worker, Domain

@admin.register(Worker)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("name", "schema_name", "on_trial", "paid_until")

@admin.register(Domain)
class DomainAdmin(admin.ModelAdmin):
    list_display = ("domain", "tenant", "is_primary")

