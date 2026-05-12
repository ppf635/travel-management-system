from django.urls import path
from . import views

urlpatterns = [
    path('', views.tour_group_list, name='tour_group_list'),
    path('<int:pk>/', views.tour_group_detail, name='tour_group_detail'),
    path('<int:pk>/cancel/', views.tour_group_cancel, name='tour_group_cancel'),
]
