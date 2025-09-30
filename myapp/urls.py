from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_appointment, name='home'),
    path('create_appointment/', views.create_appointment, name='create_appointment'),
    path('payment_success/', views.payment_success, name='payment_success'),
    # Add other paths as necessary
]

