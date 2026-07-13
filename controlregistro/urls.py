from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('api/registros/', views.api_registros, name='api_registros'),
    
]