from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FoodItem, GameSession, PlateItem

# AUTH_USER_MODEL = 'core.User' swaps out django.contrib.auth's default User,
# so we register OUR User model here (using Django's built-in UserAdmin for
# the familiar admin UI: password hashing, permissions, etc.)
admin.site.register(User, UserAdmin)
admin.site.register(FoodItem)
admin.site.register(GameSession)
admin.site.register(PlateItem)