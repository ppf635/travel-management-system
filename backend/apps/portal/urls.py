from django.urls import path
from . import views

urlpatterns = [
    path('routes/', views.public_routes, name='portal_routes'),
    path('tour-groups/', views.public_tour_groups, name='portal_tour_groups'),
    path('tour-groups/<int:pk>/', views.public_tour_group_detail, name='portal_tour_group_detail'),
    path('applications/create/', views.public_create_application, name='portal_create_application'),
    path('applications/lookup/', views.public_lookup_application, name='portal_lookup_application'),
    path('applications/<int:pk>/participants/', views.public_add_participants, name='portal_add_participants'),
    path('applications/<int:pk>/complete/', views.public_complete_application, name='portal_complete_application'),
]
