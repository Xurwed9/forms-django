from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    role_choice =[
        ('Teacher', 'teacher'),
        ('Student', 'student'),
        ('Admin', 'admin'),
    ]

    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    role = models.CharField(choices=role_choice, default='student')
    phone  = models.CharField(max_length=14, blank=True)
    photo = models.ImageField(upload_to='users/', blank=True, null=True)


    def __str__(self):
        return f'{self.email} {self.username} -> {self.phone}'



class EmailConfirm(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)

    def __str__(self):
        return self.user.username
    
    