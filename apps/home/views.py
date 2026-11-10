from django.shortcuts import render, redirect

def home(request):
    if request.user.is_authenticated:
        return render(request, 'home/dashboard.html')
    return render(request, 'home/landing.html')

def guest_game(request):
    return redirect('game:guest_game')

def game_lobby(request):
    return redirect('game:play')
