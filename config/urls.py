from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Vertically Sliced Feature Apps
    path('login/', include('apps.login.urls')),
    path('register/', include('apps.register.urls')),
    
    # Home App (handles the root domain and dashboards)
    path('', include('apps.home.urls')),
    path('game/', include('apps.game.urls')),
    path('profile/', include('apps.profiles.urls')),
    path('settings/', include('apps.user_settings.urls')),
]