from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('aboutus/', views.aboutus),
    path('contactus/', views.contactus),
    path('recap/', views.recap),
    path('teams/', views.teams),          
    path('students/', include('students.urls')),
]
