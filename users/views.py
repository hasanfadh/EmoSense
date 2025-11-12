from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import User
from django.http import JsonResponse

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            # Cek role user
            if user.role == 'admin':
                messages.success(request, f'Selamat datang kembali, {user.username} (Admin)')
                return render(request, 'dashboard/home.html')
            else:
                messages.success(request, f'Selamat datang kembali, {user.username}')
                return render(request, 'emotion/cek_emosi.html')
        else:
            messages.error(request, 'Username atau password salah.')

    return render(request, 'users/login.html')

def logout_view(request):
    logout(request)
    return redirect('users:login')