from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/donor/', views.register_donor, name='register_donor'),
    path('register/recipient/', views.register_recipient, name='register_recipient'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
