from django.shortcuts import render

def home(request):
    if request.user.is_authenticated:
        return render(request, 'home/dashboard.html')
    return render(request, 'home/landing.html')

def guest_game(request):
    return render(request, 'home/lobby.html')

def game_lobby(request):
    return render(request, 'home/lobby.html')