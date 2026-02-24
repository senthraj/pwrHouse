from django.urls import path
from . import views

urlpatterns = [
    path('mainui/', views.mainui, name='mainui'),
]