from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
import re

from .forms import CustomUserCreationForm, CustomAuthenticationForm, CustomPasswordChangeForm, ProfileUpdateForm

# Store failed login attempts (in production, use Redis or database)
failed_login_attempts = {}

def get_client_ip(request):
    """Get the client's IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def check_login_attempts(ip):
    """Check if IP has exceeded login attempts"""
    if ip in failed_login_attempts:
        attempts, first_attempt = failed_login_attempts[ip]
        if attempts >= 5:  # Lock after 5 attempts
            if timezone.now() - first_attempt < timedelta(minutes=15):
                return False, "Too many failed login attempts. Please try again in 15 minutes."
            else:
                # Reset after 15 minutes
                del failed_login_attempts[ip]
    return True, ""

def record_failed_attempt(ip):
    """Record a failed login attempt"""
    if ip in failed_login_attempts:
        attempts, first_attempt = failed_login_attempts[ip]
        failed_login_attempts[ip] = (attempts + 1, first_attempt)
    else:
        failed_login_attempts[ip] = (1, timezone.now())

def reset_login_attempts(ip):
    """Reset failed login attempts for IP"""
    if ip in failed_login_attempts:
        del failed_login_attempts[ip]

def singup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please sign in.')
            
            # Send email verification (to be implemented)
            # send_verification_email(user)
            
            return redirect('signin')
        else:
            # Display form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.capitalize()}: {error}")
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'singup.html', {'form': form})

def signin(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        ip = get_client_ip(request)
        
        # Check login attempts
        allowed, error_msg = check_login_attempts(ip)
        if not allowed:
            messages.error(request, error_msg)
            return render(request, 'signin.html', {'form': form})
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            reset_login_attempts(ip)  # Reset on successful login
            
            messages.success(request, f'Welcome back, {user.username}!')
            
            # Redirect to next parameter or dashboard
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('dashboard')
        else:
            record_failed_attempt(ip)
            messages.error(request, 'Invalid username or password.')
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'signin.html', {'form': form})

@login_required(login_url='signin')
def profile(request):
    return render(request, 'profile.html', {'user': request.user})

@login_required(login_url='signin')
def signout(request):
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('signin')

@login_required(login_url='signin')
def update_profile(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.capitalize()}: {error}")
    else:
        form = ProfileUpdateForm(instance=request.user)
    
    return render(request, 'update_profile.html', {'form': form, 'user': request.user})

@login_required(login_url='signin')
def update_password(request):
    if request.method == 'POST':
        form = CustomPasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password updated successfully!')
            return redirect('profile')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.capitalize()}: {error}")
    else:
        form = CustomPasswordChangeForm(request.user)
    
    return render(request, 'update_password.html', {'form': form, 'user': request.user})

# Email verification functions (to be implemented)
def send_verification_email(user):
    """Send email verification link (placeholder)"""
    # Implementation would use Django's email sending functionality
    # with a unique verification token
    pass

def verify_email(request, token):
    """Verify email address (placeholder)"""
    # Implementation would verify the token and activate the user
    pass
