from django.urls import path
from . import views

urlpatterns = [
    path('dolar/', views.get_latest_dolar, name='latest_dolar'),
]