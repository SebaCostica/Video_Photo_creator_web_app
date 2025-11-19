from django.urls import path

from video_presenter_app import views

urlpatterns = [
    path('', views.HomeTemplateView.as_view(), name='home'),
]
