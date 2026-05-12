from django.urls import path
from . import views

urlpatterns = [
    path('', views.application_list, name='application_list'),
    path('<int:pk>/', views.application_detail, name='application_detail'),
    path('<int:pk>/pay-deposit/', views.application_pay_deposit, name='application_pay_deposit'),
    path('<int:pk>/participants/', views.application_add_participants, name='application_add_participants'),
    path('<int:pk>/complete/', views.application_complete, name='application_complete'),
    path('participants/<int:pk>/', views.participant_update, name='participant_update'),
]
