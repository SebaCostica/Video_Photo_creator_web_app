from django.contrib.staticfiles.storage import staticfiles_storage
from django.urls import path
from django.views.generic import RedirectView

from file_upload.views import FileListView, FileListCreatorView, FileUploadUpdateView, FileUploadDeleteView, \
    ServiciuCreateView, ServiciuListView, ServiciuUpdateView, ServiciuDeleteView, \
    FileUploadCreateView, ServiciuDetailView, download_file_by_token_view, TokenPage, VimeoListView, VimeoCreateView, \
    VimeoDeleteView

urlpatterns = [
    path('create-upload/', FileUploadCreateView.as_view(), name='create_upload'),
    path('favicon.ico/', RedirectView.as_view(url=staticfiles_storage.url('img/favicon.ico'))),
    path('uploaded-files/', FileListView.as_view(), name='uploaded_files'),
    path('upload-management/', FileListCreatorView.as_view(), name='creator_upload_list'),
    path('update-file-upload/<int:pk>/', FileUploadUpdateView.as_view(), name='update_file_upload'),
    path('delete-file/<int:pk>/', FileUploadDeleteView.as_view(), name='delete_file'),
    path('create-service/', ServiciuCreateView.as_view(), name='create_service'),
    path('list-service/', ServiciuListView.as_view(), name='list_service'),
    path('update-service/<int:pk>/', ServiciuUpdateView.as_view(), name='update_serviciu'),
    path('delete-service/<int:pk>/', ServiciuDeleteView.as_view(), name='delete_serviciu'),
    path('services-details/<int:pk>/', ServiciuDetailView.as_view(), name='service_details'),
    path('token-use/', download_file_by_token_view, name='token_use'),
    path('token-download/<int:pk>/', TokenPage.as_view(), name='token_download'),
    path('vimeo-links/', VimeoListView.as_view(), name='vimeo_links'),
    path('vimeo-create/', VimeoCreateView.as_view(), name='vimeo_create'),
    path('vimeo-delete/<int:pk>', VimeoDeleteView.as_view(), name='vimeo_delete'),

]
