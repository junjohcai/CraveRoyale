from django.urls import path
from . import views

app_name = 'game'

urlpatterns = [
    path('', views.play_game, name='play'),
    path('lobby/', views.play_game, name='lobby'),
    path('guest/', views.guest_game, name='guest_game'),
    path('api/save-session/', views.save_session, name='save_session'),
]
