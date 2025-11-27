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

    #5 User Terbaru (Recent 5 Users)
    recent_users = User.objects.order_by('-date_joined')[:5]
    
    #5 Cek Emosi Terbaru (Recent 5 Cek Emosi)
    recent_cek_emosi = CekEmosi.objects.select_related('user').order_by('-tanggal')[:5]
    
    context = {
        'total_users': total_users,
        'total_cek_emosi': total_cek_emosi,
        'recent_users': recent_users,
        'recent_cek_emosi': recent_cek_emosi,
    }

    return render(request, 'dashboard/home.html', context)

