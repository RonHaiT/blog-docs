from django.contrib import admin
from .models import Dish, Tag, Spice, Category


class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'cooking_time', 'difficulty')
    search_fields = ('name', 'ingredients', 'preparation_method')


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')


class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)


class SpiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')


admin.site.register(Dish, DishAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Tag, TagAdmin)
admin.site.register(Spice, SpiceAdmin)
