from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError

def validate_email(value):
    if not value.endswith('@gmail.com'):
        raise ValidationError('Email address must end with @gmail.com')
class Person(AbstractUser):
    email = models.EmailField(unique=True,validators=[validate_email])
    def __str__(self):
        return self.username #héritage de la classe abstraite
class Task(models.Model):
  #liste déroulante
    STATUS_CHOICES = [
        ('TODO' ,'To Do'),
        ('IN_PROGRESS' ,'in Progress'),
        ('DONE' ,'Done' ),

    ]
    title  =models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateField(null=True,blank=True)
    status = models.CharField(max_length=50,default='TO-DO' ,choices=STATUS_CHOICES)
    assigned_to = models.ForeignKey(Person,on_delete=models.CASCADE,related_name='tasks')


    def __str__(self):
        return self.title