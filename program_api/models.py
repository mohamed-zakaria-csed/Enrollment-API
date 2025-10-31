from django.db import models

class Program(models.Model):
    title = models.CharField(max_length=150)
    program_code = models.CharField(max_length=10, unique=True)
    duration_weeks = models.IntegerField(default=4)
    
    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title