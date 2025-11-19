"""
WSGI config for video_presenter project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file_carusel, see
https://docs.djangoproject.com/en/3.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'video_presenter.settings')


application = get_wsgi_application()
