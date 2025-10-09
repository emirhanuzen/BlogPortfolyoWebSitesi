from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            'title', 'description', 'image', 'status',
            'full_name', 'about', 'email', 'phone',
            'location', 'website', 'github', 'linkedin'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Proje başlığını giriniz'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Proje açıklamasını giriniz', 'rows': 4}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Adınızı ve soyadınızı giriniz'}),
            'about': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Kendiniz hakkında kısa bir bilgi giriniz', 'rows': 4}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'E-posta adresinizi giriniz'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Telefon numaranızı giriniz'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bulunduğunuz şehir/ülke'}),
            'website': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'Website adresiniz (varsa)'}),
            'github': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'GitHub profil adresiniz (varsa)'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'LinkedIn profil adresiniz (varsa)'}),
        } 