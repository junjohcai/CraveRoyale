from django.shortcuts import render

def guest_game(request):
    # This will load the game for guest users
    return render(request, 'game/game.html')