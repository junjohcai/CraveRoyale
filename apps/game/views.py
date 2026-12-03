import json
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .food_catalog import DEFAULT_CATEGORIES, FOOD_CATALOG
from core.models import FoodItem, GameSession, PlateItem

def play_game(request, is_guest=False):
    """
    Main tournament arena view.
    Loads category settings and food catalog for couch-play / single-device tournaments.
    Supports specific gameplay presets: standard, squad, datenight, clash.
    """
    preset = request.GET.get('preset', 'standard').lower().strip()
    if preset not in ['standard', 'squad', 'datenight', 'clash']:
        preset = 'standard'

    catalog = list(FOOD_CATALOG)
    existing_names = {item['name'].strip().lower() for item in catalog}

    # Safely incorporate any extra FoodItems added via Django Admin (excluding built-in catalog items)
    try:
        db_items = FoodItem.objects.all()
        for item in db_items:
            normalized_name = (item.name or '').strip().lower()
            if not normalized_name or normalized_name in existing_names:
                continue
            existing_names.add(normalized_name)

            # Map item category if it matches, else default to 'main'
            cat = (item.category or 'main').lower().strip()
            if cat not in [c['id'] for c in DEFAULT_CATEGORIES]:
                cat = 'main'
            catalog.append({
                'id': f'db-{item.id}',
                'name': item.name,
                'category': cat,
                'emoji': '🍽️',
                'tag': 'Custom',
                'desc': f'Added to menu: {item.name}'
            })
    except Exception:
        # Fall back to built-in catalog if database is not reachable or empty
        pass

    context = {
        'is_guest': is_guest or (not request.user.is_authenticated),
        'username': request.user.username if request.user.is_authenticated else 'Host',
        'categories': DEFAULT_CATEGORIES,
        'food_catalog': catalog,
        'preset': preset,
    }
    return render(request, 'game/game.html', context)

def guest_game(request):
    """Explicit guest quick-play entry point."""
    return play_game(request, is_guest=True)

@require_POST
def save_session(request):
    """
    API endpoint to record the completed feast results for authenticated users.
    Safely saves game session and plates into Supabase/PostgreSQL.
    """
    if not request.user.is_authenticated:
        return JsonResponse({
            'status': 'guest',
            'message': 'Guest mode: feast complete! Create an account to record your meal tournaments.'
        })

    try:
        data = json.loads(request.body)
        courses = data.get('courses', [])
        table_name = data.get('tableName', 'CraveRoyale Feast')

        # Find the overall main course winner or the first winner to link as winning_food
        main_winner_name = None
        for course in courses:
            if course.get('category') == 'main' and course.get('winner_name'):
                main_winner_name = course.get('winner_name')
                break
        if not main_winner_name and courses and courses[0].get('winner_name'):
            main_winner_name = courses[0].get('winner_name')

        winning_food_obj = None
        if main_winner_name:
            winning_food_obj, _ = FoodItem.objects.get_or_create(
                name=main_winner_name[:100],
                defaults={'category': 'Main'}
            )

        # Create the GameSession record
        session = GameSession.objects.create(
            host=request.user,
            is_active=False,
            winning_food=winning_food_obj
        )

        # Record all plates submitted by friends across all rounds
        for course in courses:
            plates = course.get('plates', [])
            for plate in plates:
                plate_name = plate.get('name') or plate.get('food_name') or 'Craving'
                player = plate.get('player') or plate.get('added_by_guest') or 'Friend'
                food_obj, _ = FoodItem.objects.get_or_create(
                    name=plate_name[:100],
                    defaults={'category': course.get('category', 'Main').capitalize()}
                )
                PlateItem.objects.create(
                    game=session,
                    food=food_obj,
                    added_by_guest=player[:50]
                )

        return JsonResponse({
            'status': 'success',
            'session_id': session.id,
            'message': f'🎉 Feast saved to history as Game #{session.id}!'
        })

    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': f'Could not save match: {str(e)}'
        }, status=500)
