from django.contrib import admin
from .models import InputLog


@admin.register(InputLog)
class InputLogAdmin(admin.ModelAdmin):
    list_display = ('name', 'message', 'created_at')
    list_filter = ('name', 'created_at')
    search_fields = ('name', 'message')
