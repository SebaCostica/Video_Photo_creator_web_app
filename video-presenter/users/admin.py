from django.contrib import admin

# Register your models here.
from users.models import UserExtend

admin.site.register(UserExtend)