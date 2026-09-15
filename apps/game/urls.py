from django.urls import path
from . import views

app_name = 'game'

urlpatterns = [
    # Assuming your view is called guest_game
    path('guest/', views.guest_game, name='guest_game'), 
]