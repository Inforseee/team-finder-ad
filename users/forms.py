from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate
from .models import User

class CustomUserCreationForm(forms.ModelForm):
    name = forms.CharField(max_length=150, label="Имя", widget=forms.TextInput(attrs={'placeholder': 'Имя'}))
    surname = forms.CharField(max_length=150, label="Фамилия", widget=forms.TextInput(attrs={'placeholder': 'Фамилия'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Пароль'}), label="Пароль")

    class Meta:
        model = User
        fields = ('email',)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['name']
        user.last_name = self.cleaned_data['surname']
        user.username = self.cleaned_data['email']
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class CustomAuthenticationForm(AuthenticationForm):
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'autofocus': True, 'placeholder': 'Email'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'username' in self.fields:
            del self.fields['username']

    def clean(self):
        email = self.cleaned_data.get('email')
        password = self.cleaned_data.get('password')
        if email is not None and password:
            self.user_cache = authenticate(self.request, email=email, password=password)
            if self.user_cache is None:
                raise self.get_invalid_login_error()
            else:
                self.confirm_login_allowed(self.user_cache)
        return self.cleaned_data

class UserEditForm(forms.ModelForm):
    # Явно объявляем поля так, как их ждет HTML-шаблон
    name = forms.CharField(max_length=150, label="Имя", required=False)
    surname = forms.CharField(max_length=150, label="Фамилия", required=False)
    about = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}), label="О себе", required=False)
    github_url = forms.URLField(label="GitHub", required=False)

    class Meta:
        model = User
        fields = ('avatar', 'phone') # Остальные поля берем из модели

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Предзаполняем поля текущими данными пользователя
        if self.instance:
            self.fields['name'].initial = self.instance.first_name
            self.fields['surname'].initial = self.instance.last_name
            self.fields['about'].initial = self.instance.bio
            self.fields['github_url'].initial = self.instance.github

    def save(self, commit=True):
        user = super().save(commit=False)
        # Сохраняем данные из формы в поля модели
        user.first_name = self.cleaned_data['name']
        user.last_name = self.cleaned_data['surname']
        user.bio = self.cleaned_data['about']
        user.github = self.cleaned_data['github_url']
        
        if commit:
            user.save()
        return user