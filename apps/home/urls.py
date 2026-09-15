from django.urls import path
from . import views
app_name = 'home'
urlpatterns = [
    path('', views.home, name='home'),
    path('guest-game/', views.guest_game, name='guest_game'),
    path('game-lobby/', views.game_lobby, name='game-lobby'),
]