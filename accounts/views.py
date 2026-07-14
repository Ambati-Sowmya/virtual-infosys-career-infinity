from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser, UserProfile
from .forms import UserProfileForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        role = request.POST.get('role')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        education = request.POST.get('education')
        password = request.POST.get('password')

        if not CustomUser.objects.filter(email=email).exists():
            user = CustomUser.objects.create_user(
                username=email, 
                email=email, 
                password=password,
                full_name=full_name,
                phone_number=phone,
                target_role=role,
                date_of_birth=dob if dob else None,
                gender=gender,
                education=education
            )
            # Create a blank profile
            UserProfile.objects.create(user=user)
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            messages.error(request, 'Email is already registered.')
            
    return render(request, 'accounts/register.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # In Django, username is the default authentication field. Our CustomUser uses email as USERNAME_FIELD
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            
            # Workflow check: Does user have a completed profile?
            profile, created = UserProfile.objects.get_or_create(user=user)
            if not profile.is_profile_complete:
                return redirect('profile_creation')
            else:
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid email or password.')

    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def profile_creation_view(request):
    # Fetch or create the user's profile
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # If they already completed it, don't let them recreate (optional, but good for workflow)
    if profile.is_profile_complete:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            profile_instance = form.save(commit=False)
            profile_instance.is_profile_complete = True
            profile_instance.save()
            messages.success(request, 'Profile created successfully!')
            return redirect('dashboard')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'accounts/profile_creation.html', {'form': form})

@login_required(login_url='login')
def dashboard_view(request):
    # Workflow enforcement: If they hit dashboard without completing profile, send them back
    try:
        profile = request.user.userprofile
        if not profile.is_profile_complete:
            return redirect('profile_creation')
    except UserProfile.DoesNotExist:
        return redirect('profile_creation')
        
    return render(request, 'accounts/dashboard.html', {'profile': profile})
