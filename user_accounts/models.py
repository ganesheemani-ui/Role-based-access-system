from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser,AbstractBaseUser,PermissionsMixin
from .managing import Manager

##permissions control access to APIs.
class Account(AbstractBaseUser,PermissionsMixin):
    username = models.CharField(max_length=255,null=False)
    email = models.EmailField(max_length=255,unique=True,null=False)
    is_active = models.BooleanField(default=True)
    issubscribeduser = models.BooleanField(default=False)
    create_at = models.DateField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username','password']
    
    objects=Manager()
    
    def __str__(self):
        return self.email