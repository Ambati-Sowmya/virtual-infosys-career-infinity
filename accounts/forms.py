from django import forms
from .models import UserProfile

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['current_status', 'detailed_education', 'area_of_interest', 'skills', 'experience', 'resume']
        widgets = {
            'current_status': forms.Select(attrs={'class': 'form-control'}),
            'detailed_education': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'e.g., B.Tech in Computer Science from XYZ University (2020-2024)'}),
            'area_of_interest': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Data Science, Web Development'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Python, Django, Machine Learning...'}),
            'experience': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Software Engineer Intern at ABC Corp...'}),
            'resume': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf,.doc,.docx'}),
        }
