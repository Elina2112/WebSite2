from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass  # Используем стандартные поля AbstractUser


class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note by {self.user.username}"