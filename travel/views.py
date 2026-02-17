from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Itinerary


def landing(request):
    return render(request, 'travel/landing.html')


def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']

        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('login')

    return render(request, 'travel/register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'travel/login.html')


def generate_plan(destination, duration, preferences):
    plan = ""
    for day in range(1, int(duration) + 1):
        plan += f"Day {day} in {destination}:\n"
        plan += f"- Explore top attractions\n"
        plan += f"- Enjoy {preferences} activities\n"
        plan += f"- Try local food\n\n"
    return plan


@login_required
def dashboard(request):
    if request.method == "POST":
        destination = request.POST['destination']
        duration = request.POST['duration']
        preferences = request.POST['preferences']

        plan = generate_plan(destination, duration, preferences)

        Itinerary.objects.create(
            user=request.user,
            destination=destination,
            duration=duration,
            preferences=preferences,
            generated_plan=plan
        )

    itineraries = Itinerary.objects.filter(user=request.user)

    return render(request, 'travel/dashboard.html', {
        'itineraries': itineraries
    })


def logout_view(request):
    logout(request)
    return redirect('login')
