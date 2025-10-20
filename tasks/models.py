from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)  # ← CORRETO: models.CharField
    completed = models.BooleanField(default=False)  # ← CORRETO: models.BooleanField
    created_at = models.DateTimeField(auto_now_add=True)  # ← CORRETO: models.DateTimeField

    def __str__(self):
        return self.title