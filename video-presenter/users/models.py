from django.db import models
from django.contrib.auth.models import User


class UserExtend(User):
    phone = models.CharField(max_length=20, null=False, blank=False)

# Create your models here.
