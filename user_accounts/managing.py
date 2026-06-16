from django.contrib.auth.models import BaseUserManager

##REST APIs allow frontend/mobile apps to communicate with backend.

class Manager(BaseUserManager):
    def create_user(self,username,email,issubscribeduser,password=None):
        if not email:
            raise ValueError("Users must have an email address")
        user = self.model(username=username,email=self.normalize_email(email),issubscribeduser=issubscribeduser)
        user.set_password(password)
        user.save(using=self._db)
        return user