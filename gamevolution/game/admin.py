from django.contrib import admin
from .models import Category, Game, Creator, Character


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'release_year', 'rating', 'is_published', 'creator')
    list_filter = ('is_published', 'category', 'release_year')
    search_fields = ('title', 'discription', 'history_relise', 'screen_shot_1', 'screen_shot_2', 'screen_shot_3', 'memory', 'platform')

# не изменять данные 
    readonly_fields = ('time_create', 'time_update')

# Картечж будет содержатьб другие картеджы

    fieldsets = (
        # Картеджи состоящие из двух, Заголовок и словарей с настройками и ключ fields
        ('Основная Информация', {
           'fields': ('title', 'description', 'poster',)
        }), 
        ('Данные о релизе', {
           'fields': (('release_year', 'rating', 'history_relise', 'screen_shot_1', 'screen_shot_2', 'screen_shot_3' ),)
        }), 
        ('Связи', {
           'fields': ('creator', 'category', 'memory', 'platform' )
        }), 
        ('Статус', {
           'classes':('collapse',),
           'fields': ('is_published', 'time_create', 'time_update')
        })
    )

@admin.register(Category)
class GameAdmin(admin.ModelAdmin):
    pass

@admin.register(Creator)
class GameAdmin(admin.ModelAdmin):
    pass

@admin.register(Character)
class GameAdmin(admin.ModelAdmin):
    list_display = ('name', 'last_name')
    search_fields = ('first_name', 'last_name')