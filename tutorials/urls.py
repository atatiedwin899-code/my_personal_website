from django.urls import path
from . import views

urlpatterns = [
    path('', views.cad_list, name='cad_list'),
    path('programming/', views.programming_page, name='programming'),
    path('simulations/', views.simulations_page, name='simulations'),
    path('about/', views.about_page, name='about'),
    path('software/', views.software_page, name='software'),      # New Route
    path('tech-support/', views.tech_support_page, name='tech_support'),  # New Route
]