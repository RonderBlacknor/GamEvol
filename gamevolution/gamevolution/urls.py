from django.urls import path, include
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from game.views import *

urlpatterns = [
    path('', index, name='home'),
    path('game_all/', game_all, name='game_all'),
    path('admin/', admin.site.urls), 
    path('game/<int:game_id>/', show_game, name='game'),
    path('about/', about, name='about'),
    path('events/', events, name='events'),
    path('category/<int:category_id>/', category, name='category'),
    path('creator/<int:creator_id>/', creator_show, name='creator'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('singup/', SingUpView.as_view(), name='singup'), 
    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)