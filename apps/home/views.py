from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Subquery
from core.models import GameSession, FoodItem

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

@login_required(login_url='login:login')
def records_view(request):
    current_user = request.user

    # Fetch tournament matches with winning food details
    games = GameSession.objects.select_related('winning_food', 'host').filter(
        host=current_user,
        winning_food__isnull=False
    ).order_by('-id')

    # Fetch champion dishes that have won at least one tournament
    inner_winning_ids = GameSession.objects.filter(
        host=current_user,
        winning_food__isnull=False
    ).values('winning_food_id')

    champion_foods = FoodItem.objects.filter(
        id__in=Subquery(inner_winning_ids)
    ).distinct().order_by('name')

    games_list = []
    champions_list = []

    try:
        games_list = list(games)
        champions_list = list(champion_foods)
        
        # Calculate how many times each dish won in this user's tournaments
        for food in champions_list:
            food.times_won = sum(1 for g in games_list if g.winning_food_id == food.id)

        # Sort top to bottom: most won to least won, then alphabetically
        champions_list.sort(key=lambda f: (-f.times_won, f.name.lower()))

        # Display Top 10 only
        champions_list = champions_list[:10]
    except Exception as e:
        try:
            messages.warning(request, f"Database note: {str(e)}")
        except Exception:
            pass

    context = {
        'games': games_list,
        'champion_foods': champions_list,
        'total_feasts': len(games_list),
        'total_champions': len(champions_list),
    }

    return render(request, 'home/records.html', context)

