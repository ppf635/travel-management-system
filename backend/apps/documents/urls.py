from django.urls import path
from . import views

urlpatterns = [
    path('balance-notices/', views.balance_notice_list, name='balance_notice_list'),
    path('balance-notices/generate/', views.balance_notice_generate, name='balance_notice_generate'),
    path('balance-notices/<int:pk>/print/', views.balance_notice_print, name='balance_notice_print'),
    path('balance-notices/<int:pk>/pay/', views.balance_notice_pay, name='balance_notice_pay'),
    path('financial-exports/', views.financial_export_list, name='financial_export_list'),
    path('financial-exports/<int:pk>/', views.financial_export_detail, name='financial_export_detail'),
    path('financial-exports/generate/', views.financial_export_generate, name='financial_export_generate'),
]
