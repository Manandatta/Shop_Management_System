from django.urls import path
from . import views

urlpatterns = [
    path('', views.singup, name='singup'),  # Home page view
    path('signin/', views.signin, name='signin'),  # Sign-in view
    path('profile/', views.profile, name='profile'),  # Profile view
    path('signout/', views.signout, name='signout'),  # Sign-out view
    path('update_profile/', views.update_profile, name='update_profile'),  # Update profile view
    path('update_password/', views.update_password, name='update_password'),  # Update password
]

