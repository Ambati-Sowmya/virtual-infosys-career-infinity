from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    target_role = models.CharField(max_length=100, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
        ('N', 'Prefer not to say'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    education = models.CharField(max_length=255, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'full_name']

    def __str__(self):
        return self.email

class UserProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('fresher', 'Fresher'),
        ('experienced', 'Experienced'),
    ]
    current_status = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    
    # We can ask for more detailed education here if needed
    detailed_education = models.TextField(blank=True, null=True, help_text="Provide detailed education history")
    
    area_of_interest = models.CharField(max_length=255, blank=True, null=True)
    skills = models.TextField(blank=True, null=True, help_text="Comma separated skills")
    experience = models.TextField(blank=True, null=True, help_text="Describe your work experience")
    
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    
    is_profile_complete = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.full_name}'s Profile"
