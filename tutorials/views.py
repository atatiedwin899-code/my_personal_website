from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.utils import timezone
from django.db import models 

# CRITICAL FIX: Ensure all three models are imported here!
from .models import Tutorial, SoftwareResource, SupportTicket

def cad_list(request):
    now = timezone.now()
    active_tutorials = Tutorial.objects.filter(
        models.Q(expires_at__gt=now) | models.Q(expires_at__isnull=True)
    ).order_by('-uploaded_at')
    
    context = {
        'mechanical': active_tutorials.filter(department='mechanical'),
        'civil': active_tutorials.filter(department='civil'),
        'water_resources': active_tutorials.filter(department='water_resources'),
        'electrical': active_tutorials.filter(department='electrical'),
    }
    return render(request, 'tutorials/list.html', context)

def programming_page(request):
    return render(request, 'tutorials/programming.html')

def simulations_page(request):
    return render(request, 'tutorials/simulations.html')

def about_page(request):
    return render(request, 'tutorials/about.html')

def software_page(request):
    software_items = SoftwareResource.objects.all().order_by('name')
    return render(request, 'tutorials/software.html', {'software_items': software_items})

def tech_support_page(request):
    # Fetch all published troubleshooting logs, newest first
    tickets = SupportTicket.objects.all().order_by('-uploaded_at')
    return render(request, 'tutorials/tech_support.html', {'tickets': tickets})