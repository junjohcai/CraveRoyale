from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from .models import Profile

@login_required
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        display_name = request.POST.get('display_name', '').strip()
        avatar = request.POST.get('avatar', '').strip()

        current_password = request.POST.get('current_password', '')
        new_password = request.POST.get('new_password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # 1. Update Display Name (stored in Profile.full_name and User.first_name)
        if display_name:
            profile.full_name = display_name
            request.user.first_name = display_name
        else:
            profile.full_name = ''
            request.user.first_name = ''

        # 2. Update Profile Picture
        if avatar:
            profile.bio = avatar
        elif request.POST.get('clear_avatar') == 'true':
            profile.bio = ''

        profile.save()

        # 3. Handle Password Change (if any password fields are filled)
        password_changed = False
        if current_password or new_password or confirm_password:
            # Validate current password
            if not request.user.check_password(current_password):
                messages.error(request, "Current password is incorrect.")
                return render(request, 'profiles/profile.html', {'profile': profile})

            # Check matching new passwords
            if new_password != confirm_password:
                messages.error(request, "New password and confirmation do not match.")
                return render(request, 'profiles/profile.html', {'profile': profile})

            # Validate new password rules
            try:
                validate_password(new_password, request.user)
            except ValidationError as e:
                for error in e.messages:
                    messages.error(request, error)
                return render(request, 'profiles/profile.html', {'profile': profile})

            # Set new password and maintain login session
            request.user.set_password(new_password)
            request.user.save()
            update_session_auth_hash(request, request.user)
            password_changed = True
        else:
            request.user.save()

        if password_changed:
            messages.success(request, "Profile and password updated successfully! 🔒✨")
        else:
            messages.success(request, "Profile updated successfully! ✨")

        return redirect('profiles:profile')

    return render(request, 'profiles/profile.html', {
        'profile': profile
    })
