from django.db import models
from django.contrib.auth.models import User
import os 
from django.core.validators import RegexValidator

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE , related_name = "profile")


    first_name = models.CharField(max_length = 255, null = True, blank = True)
    last_name = models.CharField(max_length = 255, null = True, blank = True)
    address = models.TextField(blank=True, null=True)
    phone_number = models.CharField (max_length = 10, null=True, blank=True )
    city = models.CharField(max_length=15, null=True, blank=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    
    def save(self,*args,**kwargs):
        try:
            old = UserProfile.objects.get(pk=self.pk)
            if old.profile_image and old.profile_image != self.profile_image:
                if os.path.isfile(old.profile_image.path):
                    os.remove(old.profile_image.path)
        except  UserProfile.DoesNotExist:
            pass

        super().save(*args, **kwargs)




