import json
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Project
from .forms import ProjectForm
from users.models import Skill

class ProjectListView(ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset()
        skill = self.request.GET.get('skill')
        if skill:
            queryset = queryset.filter(skills__name=skill)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['all_skills'] = Skill.objects.all().order_by('name')
        context['active_skill'] = self.request.GET.get('skill')
        return context

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/project-details.html'
    context_object_name = 'project'

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/create-project.html'
    success_url = reverse_lazy('projects:project_list')
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/create-project.html'
    def get_success_url(self):
        return reverse_lazy('projects:project_detail', kwargs={'pk': self.object.pk})
    def test_func(self):
        return self.get_object().owner == self.request.user

def skill_search(request):
    q = request.GET.get('q', '').strip()
    if q:
        skills = Skill.objects.filter(name__icontains=q).order_by('name')[:10]
    else:
        skills = Skill.objects.none()
    data = [{'id': s.id, 'name': s.name} for s in skills]
    return JsonResponse(data, safe=False)

@require_POST
def add_project_skill(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.user != project.owner:
        return JsonResponse({'error': 'Forbidden'}, status=403)
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    skill_id = data.get('skill_id')
    name = data.get('name')
    if skill_id:
        try:
            skill = Skill.objects.get(id=skill_id)
        except Skill.DoesNotExist:
            return JsonResponse({'error': 'Skill not found'}, status=404)
    elif name:
        skill, created = Skill.objects.get_or_create(name__iexact=name, defaults={'name': name})
    else:
        return JsonResponse({'error': 'No skill provided'}, status=400)
    project.skills.add(skill)
    return JsonResponse({'id': skill.id, 'name': skill.name})

@require_POST
def remove_project_skill(request, pk, skill_id):
    project = get_object_or_404(Project, pk=pk)
    if request.user != project.owner:
        return JsonResponse({'error': 'Forbidden'}, status=403)
    try:
        skill = Skill.objects.get(id=skill_id)
        project.skills.remove(skill)
        return JsonResponse({'status': 'ok'})
    except Skill.DoesNotExist:
        return JsonResponse({'error': 'Skill not found'}, status=404)

@require_POST
def participate_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.user in project.participants.all():
        project.participants.remove(request.user)
        return JsonResponse({'status': 'left'})
    else:
        project.participants.add(request.user)
        return JsonResponse({'status': 'joined'})

@require_POST
def complete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.user == project.owner:
        project.status = 'closed'
        project.save()
        return JsonResponse({'status': 'closed'})
    return JsonResponse({'error': 'Forbidden'}, status=403)