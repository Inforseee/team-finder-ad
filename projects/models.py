from django.db import models
from django.conf import settings
from users.models import Skill

class Project(models.Model):
    STATUS_CHOICES = [
        ('open', 'Открытый'),
        ('closed', 'Закрытый'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='open', verbose_name="Статус")
    github_url = models.URLField(blank=True, verbose_name="Ссылка на GitHub")
    
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='projects', verbose_name="Автор")
    participants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='participated_projects', blank=True, verbose_name="Участники")
    skills = models.ManyToManyField(Skill, blank=True, related_name='projects', verbose_name="Необходимые навыки")

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']