from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # You can add stats here later anytime, for example:
    # total_wins = models.IntegerField(default=0)
    pass

class FoodItem(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, default='Main')
    # We will keep it simple with text first. Images can be added later!

    def __str__(self):
        return self.name

class GameSession(models.Model):
    # Null=True allows Guest games to exist without a registered host
    host = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    winning_food = models.ForeignKey(FoodItem, on_delete=models.SET_NULL, null=True, blank=True, related_name='won_games')

    def __str__(self):
        return f"Game {self.id} - {self.created_at.strftime('%Y-%m-%d')}"

class PlateItem(models.Model):
    game = models.ForeignKey(GameSession, on_delete=models.CASCADE)
    food = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    added_by_guest = models.CharField(max_length=50, blank=True) # If a friend types a custom craving

    def __str__(self):
        return f"{self.food.name} in Game {self.game.id}"