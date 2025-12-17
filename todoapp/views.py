from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

def home(request):
    return render(request, 'todoapp/todo.html', {})


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        email = request.POST.get('email', '')
        password = request.POST.get('password', '')

        context = {
            'username': username,
            'email': email,
        }

        if len(password) < 3:
            messages.error(request, "Password must be at least 3 characters long.")
            return render(request, 'todoapp/register.html', context)

        get_all_users_by_username = User.objects.filter(username=username)

        if get_all_users_by_username.exists():
            messages.error(request, "Username already exists. Please choose a different one.")
            return render(request, 'todoapp/register.html', context)

        # Create a new user
        new_user = User.objects.create_user(username=username, email=email, password=password)
        new_user.save()

        messages.success(request, "Registration successful. Please log in.")
        return redirect('login')
    return render(request, 'todoapp/register.html', {})


def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('uname', '')
        password = request.POST.get('pass', '')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home-page')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login', {'username': username})
    return render(request, 'todoapp/login.html', {})