from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


def register_user(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            return render(
                request,
                'accounts/register.html',
                {"error": 'Passwords do not match'}
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                'accounts/register.html',
                {"error": 'Username already exists'}
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('login_user')

    return render(request, 'accounts/register.html')


def login_user(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if not user:
            return render(
                request,
                'accounts/login.html',
                {"error": 'Username or password is incorrect!'}
            )

        login(request, user)

        print(user.username)

        return redirect('book_list')

    return render(request, 'accounts/login.html')


def logout_user(request):

    logout(request)

    return redirect('login_user')