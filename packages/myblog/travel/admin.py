from django.contrib import admin
from .models import *


@admin.register(Travel)
class TravelAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'desc', 'created', 'updated', 'is_top', 'level']
    list_filter = ['is_top', 'level']