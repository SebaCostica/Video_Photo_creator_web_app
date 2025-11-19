from django.contrib import admin

# Register your models here.
from file_upload.models import FileUpload
from file_upload.models import Serviciu


admin.site.register(FileUpload)
admin.site.register(Serviciu)

