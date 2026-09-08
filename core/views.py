from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserCreationForm
from .models import GameSession, FoodItem

def home(request):
    if request.user.is_authenticated:
        return render(request, 'home/dashboard.html', {'user': request.user})
    return render(request, 'home/landing.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save() # Saves the user account without logging them in
            return redirect('login') # Redirects straight to the login page
    else:
        form = CustomUserCreationForm()
    return render(request, 'home/register.html', {'form': form})


def guest_game(request):
    # Automatically creates a game session without a host login
    session = GameSession.objects.create(host=None)
    return redirect('game_lobby', session_id=session.id)

def game_lobby(request, session_id):
    session = GameSession.objects.get(id=session_id)
    foods = FoodItem.objects.all() # Fetch your visual catalog of food
    return render(request, 'home/lobby.html', {'session': session, 'foods': foods})