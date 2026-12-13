from django.urls import path

from . import views

urlpatterns = [
    path('test/', views.test, name='test'),
    path('profile/', views.profile, name='profile'),
    path('login/', views.login_user, name='login'),
    path('register/', views.register_user, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
]