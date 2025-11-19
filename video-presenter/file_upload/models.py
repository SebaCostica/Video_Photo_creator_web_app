from datetime import timedelta

from django.contrib.auth.models import Group, User
from django.db import models
from django.utils import timezone

from users.models import UserExtend


class FileUpload(models.Model):
    file = models.FileField(upload_to='static/')
    creator = models.ForeignKey(UserExtend, on_delete=models.SET_NULL, null=True, blank=True, related_name='creator')
    upload_date = models.DateTimeField(default=timezone.now)
    visibility_date = models.DateTimeField(default=timezone.now() + timedelta(days=30))
    assigned_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                      related_name='assigned_user')
    token = models.CharField(max_length=30, default="", unique=True)
    sent_warning_mail = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.file}'

    def delete(self, *args, **kwargs):
        self.file.delete()
        super().delete(*args, **kwargs)


class Serviciu(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()
    short_description = models.CharField(max_length=50)
    image = models.ImageField(upload_to='static/services/')
    promoted = models.BooleanField(default=False)


    def delete(self, *args, **kwargs):
        self.image.delete()
        super().delete(*args, **kwargs)

    def __str__(self):
        return f'{self.name}'


class VimeoLinks(models.Model):
    link_vimeo = models.CharField(max_length=255)
    serviciu = models.ForeignKey(Serviciu, on_delete=models.CASCADE)
