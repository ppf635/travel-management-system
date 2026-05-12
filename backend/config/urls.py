from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.accounts.urls')),
    path('api/routes/', include('apps.routes.urls')),
    path('api/tour-groups/', include('apps.tours.urls')),
    path('api/applications/', include('apps.applications.urls')),
    path('api/', include('apps.documents.urls')),
    path('api/', include('apps.cancellations.urls')),
    path('api/portal/', include('apps.portal.urls')),
]
