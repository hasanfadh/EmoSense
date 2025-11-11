from django.shortcuts import render, redirect
from django.db.models import Count
from users.models import User
from emotion.models import CekEmosi
# from users.decorators import admin_required

# @admin_required
def dashboard_home(request):
    #Total user dan total cek emosi (Statistik Cards)
    total_users = User.objects.count()
    total_cek_emosi = CekEmosi.objects.count()
    
    context = {
        'total_users': total_users,
        'total_cek_emosi': total_cek_emosi,
    }

    return render(request, 'dashboard/home.html', context)

