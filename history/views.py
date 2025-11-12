from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.contrib import messages
from emotion.models import CekEmosi
from emotion.forms import TextEmotionForm, YouTubeEmotionForm
from ml_model.load_model import predict_emotion
from datetime import datetime, timedelta
import json
import csv

@login_required
def history_list(request): 
    # Filter berdasarkan role
    if request.user.role == 'admin':
        emotions = CekEmosi.objects.all()
    else:
        emotions = CekEmosi.objects.filter(user=request.user)