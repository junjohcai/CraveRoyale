# Added 'logout' to this import list
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.shortcuts import render, redirect

User = get_user_model()

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # 1. Check if the username exists in the database
        if not User.objects.filter(username=username).exists():
            return render(request, 'login/login.html', {
                'error': 'Username not found. Please check your spelling or register an account.'
            })

        # 2. If username exists, try to authenticate with the password
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home:home')  # Adjust to your landing/home url name
        else:
            return render(request, 'login/login.html', {
                'error': 'Incorrect password. Please try again.'
            })

    return render(request, 'login/login.html')

def logout_view(request):
    logout(request) # This will now work because we imported it at the top!
    
    return redirect('login:login')  # Redirect to the login page after logout