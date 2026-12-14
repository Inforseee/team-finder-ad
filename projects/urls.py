from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    path('', views.ProjectListView.as_view(), name='project_list'),
    path('list/', views.ProjectListView.as_view(), name='project_list_alt'),
    path('create-project/', views.ProjectCreateView.as_view(), name='project_create'),
    path('projects/create-project/', views.ProjectCreateView.as_view(), name='project_create_alt'),
    path('<int:pk>/edit/', views.ProjectUpdateView.as_view(), name='project_edit'),
    path('<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail_alt'),
    path('projects/skills/', views.skill_search, name='skill_search'),
    path('projects/<int:pk>/skills/add/', views.add_project_skill, name='add_project_skill'),
    path('projects/<int:pk>/skills/<int:skill_id>/remove/', views.remove_project_skill, name='remove_project_skill'),
    path('<int:pk>/participate/', views.participate_project, name='participate_project'),
    path('<int:pk>/complete/', views.complete_project, name='complete_project'),
]