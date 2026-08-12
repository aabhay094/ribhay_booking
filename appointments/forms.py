"""
EDIT GUIDE: Home page ka form yahi se control hota hai.
Naya field chahiye to:
  1. models.py me Appointment model me field add karo
  2. yaha 'fields' list me uska naam add karo
  3. widgets dict me uski styling/placeholder set karo
"""
from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['name', 'email', 'phone', 'project_type', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter Your Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter Your Gmail'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Enter your 10-digit mobile number'
            }),
            'project_type': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4,
                'placeholder': 'Tell us a little about your project (optional)'
            }),
        }
