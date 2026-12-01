from django.contrib import admin
from .models import Exhibit, Section


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    list_display = ('name', 'section', 'material', 'created_by', 'created_at')
    list_filter = ('section', 'created_at')
    search_fields = ('name', 'material', 'information')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('section', 'name', 'material', 'information')
        }),
        ('Фотография', {
            'fields': ('photography',)
        }),
        ('Служебная информация', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )