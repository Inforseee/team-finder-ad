from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import CustomUserCreationForm, CustomAuthenticationForm, UserEditForm
from .models import User

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True
    def get_success_url(self):
        return reverse_lazy('projects:project_list')

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('projects:project_list')
    http_method_names = ['get', 'post', 'options']

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = '/users/login/'

class UserDetailView(DetailView):
    model = User
    template_name = 'users/user-details.html'
    context_object_name = 'profile_user'

# ДОБАВЛЕНО: Логика редактирования профиля
class UserEditView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserEditForm
    template_name = 'users/edit_profile.html' 
    
    def get_object(self, queryset=None):
        return self.request.user
        
    def get_success_url(self):
        return reverse_lazy('users:user_detail', kwargs={'pk': self.request.user.pk})

from django.views.generic import ListView

class UserListView(ListView):
    model = User
    template_name = 'users/participants.html'
    context_object_name = 'users'
    paginate_by = 12

from django.contrib.auth.views import PasswordChangeView

class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'users/change_password.html'
    success_url = reverse_lazy('users:user_detail', kwargs={'pk': 0}) # Временно, переопределим ниже

    def get_success_url(self):
        return reverse_lazy('users:user_detail', kwargs={'pk': self.request.user.pk})
