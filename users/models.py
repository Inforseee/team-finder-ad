from django.contrib.auth.models import AbstractUser
from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Название навыка")

    def __str__(self):
        return self.name

class User(AbstractUser):
    avatar = models.ImageField(upload_to='avatars/', default='images/default-avatar.png', blank=True, null=True)
    bio = models.TextField(blank=True, verbose_name="О себе")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    github = models.URLField(blank=True, verbose_name="GitHub")
    skills = models.ManyToManyField(Skill, blank=True, related_name='users', verbose_name="Навыки")
    
    # Вход по email
    email = models.EmailField('email address', unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    # Свойства для HTML-шаблонов
    @property
    def name(self):
        return self.first_name

    @property
    def surname(self):
        return self.last_name

    def __str__(self):
        return f"{self.first_name} {self.last_name}" if self.first_name else self.username