from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('login', views.CustomLoginView.as_view()),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('edit-profile/', views.UserEditView.as_view(), name='edit_profile'),
    path('edit-profile', views.UserEditView.as_view()),
    path('change-password/', views.CustomPasswordChangeView.as_view(), name='password_change'),
    path('list/', views.UserListView.as_view(), name='user_list'),
    path('participants/', views.UserListView.as_view(), name='participants'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),
]