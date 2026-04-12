from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework.authtoken.models import Token
from .forms import RegisterForm
from .models import Profile

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()                      # saves user to database
            Profile.objects.create(user=user)       # create their profile too
            Token.objects.create(user=user)         # create API token for them
            login(request, user)                    # log them in right away
            messages.success(request, 'Account created!')
            return redirect('product_list')
    else:
        form = RegisterForm()                       # blank form on GET request

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)  # checks credentials
        if user:
            login(request, user)
            return redirect('product_list')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)                                 # clears the session
    return redirect('product_list')


@login_required                                     # redirects to login if not logged in
def profile_view(request):
    return render(request, 'accounts/profile.html', {'user': request.user})