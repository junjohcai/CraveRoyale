from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    # Django's built-in login/logout views:
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # New CraveRoyale game paths:
    path('guest-game/', views.guest_game, name='guest_game'),
    path('lobby/<int:session_id>/', views.game_lobby, name='game_lobby'),
]