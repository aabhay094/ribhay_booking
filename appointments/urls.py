"""
EDIT GUIDE: Naya page (4th page etc.) add karna ho to:
  1. views.py me naya function likho
  2. yaha ek naya path() add karo
  3. templates/ me uska .html banao
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('developers/', views.developers, name='developers'),
    path('success/', views.success, name='success'),
]
