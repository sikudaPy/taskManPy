from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)  # Краткое описание задачи
    description = models.TextField(blank=True, null=True)  # Подробности задачи
    completed = models.BooleanField(default=False)  # Статус выполнения задачи
    created_at = models.DateTimeField(auto_now_add=True)  # Дата создания
    updated_at = models.DateTimeField(auto_now=True)  # Дата последнего обновления

    def __str__(self):
        return self.title
