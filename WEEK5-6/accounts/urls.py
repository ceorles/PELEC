from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('login/', auth_views.LoginView.as_view(), name='logout'),

    path('register/', views.register, name='register'),
    path('dashboard/', views.register, name='dashboard'),
    path('admin_page/', views.register, name='admin_page'),
    path('staff_page/', views.register, name='staff_page'),
    path('user_page/', views.register, name='user_page'),
]
