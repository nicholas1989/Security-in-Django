from django.db import models
from accounts.managers import UserManager
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    
    username = None
    email = models.EmailField(unique=True, max_length=255)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email
