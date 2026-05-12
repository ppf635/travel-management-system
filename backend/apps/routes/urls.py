from django.urls import path
from . import views

urlpatterns = [
    path('', views.route_list, name='route_list'),
    path('<int:pk>/', views.route_detail, name='route_detail'),
    path('<int:pk>/deactivate/', views.route_deactivate, name='route_deactivate'),
    path('<int:pk>/publish-price/', views.route_publish_price, name='route_publish_price'),
    path('<int:pk>/price-history/', views.route_price_history, name='route_price_history'),
]
