# from apscheduler.schedulers.background import BackgroundScheduler
from django.apps import AppConfig












class FileUploadConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'file_upload'

    # def ready(self):
    #     from file_upload.views import send_warning_email
    #     from file_upload.models import FileUpload
    #     print('app.started.setings scheduler')
    #     scheduler = BackgroundScheduler()
    #     scheduler.add_job(send_warning_email, 'cron', second=0, minute=29)
    #     scheduler.start()
