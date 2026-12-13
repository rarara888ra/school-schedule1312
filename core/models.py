from django.db import models

# Create your models here.

class Subject(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        related_name='teachers',
        null=True
    )

    def __str__(self) -> str:
        return f'{self.first_name} {self.last_name}'
