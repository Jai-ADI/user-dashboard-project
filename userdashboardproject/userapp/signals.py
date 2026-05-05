from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import UserProfile


@receiver(post_save,sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(
            user=instance,
            first_name = instance.first_name,
            last_name = instance.last_name
        )

@receiver(post_save, sender=UserProfile)
def sync_profile_to_user(sender,instance, **kwargs):
    user = instance.user

    if instance.first_name or instance.last_name:
        if user.first_name != instance.first_name or user.last_name != instance.last_name:
            user.first_name = instance.first_name
            user.last_name = instance.last_name
            user.save()

@receiver(post_save, sender=User)
def sync_user_to_profile(sender, instance, **kwargs):
    profile = instance.userprofile
    
    if instance.first_name or instance.last_name:
        if profile.first_name != instance.first_name or profile.last_name != instance.last_name:
            profile.first_name = instance.first_name
            profile.last_name = instance.last_name
            profile.save()
    