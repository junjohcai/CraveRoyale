from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserSettings

@login_required
def settings_view(request):
    # Safely get or create the user's settings record
    user_settings, _ = UserSettings.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        user_settings.dark_mode = request.POST.get('dark_mode') == 'on'
        user_settings.email_notifications = request.POST.get('email_notifications') == 'on'
        user_settings.save()
        messages.success(request, "Preferences saved successfully! ✨")
        return redirect('user_settings:settings')

    return render(request, 'user_settings/settings.html', {
        'settings': user_settings
    })
