from django.urls import path
from . import views

urlpatterns = [
    path('cancellations/', views.cancellation_list, name='cancellation_list'),
    path('cancellations/create/', views.cancellation_create, name='cancellation_create'),
]
