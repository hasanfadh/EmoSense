from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.contrib import messages
from .models import CekEmosi
from emotion.forms import TextEmotionForm, YouTubeEmotionForm
from ml_model.load_model import predict_emotion
from datetime import datetime, timedelta
import json
import csv

# ==========================================
# CEK EMOSI VIEWS (Bisa Guest)
# ==========================================

def cek_emosi(request):
    """
    Halaman utama cek emosi
    Bisa diakses tanpa login (guest)
    """
    text_form = TextEmotionForm()
    youtube_form = YouTubeEmotionForm()
    
    context = {
        'text_form': text_form,
        'youtube_form': youtube_form,
        'user_logged_in': request.user.is_authenticated
    }
    
    return render(request, 'emotion/cek_emosi.html', context)

# Create your views here.
