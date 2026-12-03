from django.urls import path
from . import views
app_name = 'home'
urlpatterns = [
    path('', views.home, name='home'),
    path('records/', views.records_view, name='records'),
    path('guest-game/', views.guest_game, name='guest_game'),
    path('game-lobby/', views.game_lobby, name='game-lobby'),
]