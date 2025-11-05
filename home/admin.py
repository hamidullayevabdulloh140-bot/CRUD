from django.contrib import admin
from .models import Project

@admin.register(Project)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'is_active')
    list_display_links = ('title', 'created_at', 'author')
    list_filter = ('created_at', 'is_active')
    search_fields = ('title', 'author', 'desc')
    list_editable = ('is_active',)

