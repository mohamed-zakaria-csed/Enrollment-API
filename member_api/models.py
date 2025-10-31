from django.db import models
from program_api.models import Program
from datetime import date
from django.core.exceptions import ValidationError

class Member(models.Model):
    full_name = models.CharField(max_length=150)
    date_of_birth = models.DateField() 
    profile_picture = models.ImageField(upload_to='members/', null=True, blank=True)
    
    # علاقة Many-to-Many
    enrolled_programs = models.ManyToManyField(Program, related_name='members', blank=True) 
    
    def calculate_age(self):
        today = date.today()
        age = today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return age

    def clean(self):
        if self.date_of_birth and self.date_of_birth > date.today():
            raise ValidationError("Date of Birth cannot be in the future.")

    def __str__(self):
        return self.full_name