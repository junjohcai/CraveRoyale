from django.shortcuts import render, redirect
from core.models import GameSession

def home(request):
    if request.user.is_authenticated:
        total_games = 0
        recent_games = []
        try:
            total_games = GameSession.objects.filter(host=request.user).count()
            recent_games = list(GameSession.objects.filter(host=request.user).order_by('-created_at')[:3])
        except Exception:
            pass

        return render(request, 'home/dashboard.html', {
            'total_games': total_games,
            'recent_games': recent_games
        })
    return render(request, 'home/landing.html')

def guest_game(request):
    return redirect('game:guest_game')

def game_lobby(request):
    return redirect('game:play')
