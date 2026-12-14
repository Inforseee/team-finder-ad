from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ('name', 'description', 'github_url', 'status')
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Описание вашего проекта...'}),
            'name': forms.TextInput(attrs={'placeholder': 'Название проекта'}),
            'github_url': forms.URLInput(attrs={'placeholder': 'https://github.com/username/repository'}),
        }