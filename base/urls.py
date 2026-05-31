# base/urls.py
from django.urls import path
from . import views

app_name = 'base'

urlpatterns = [
    path('orcamento/<int:id>/', views.orcamento, name='orcamento'),
]