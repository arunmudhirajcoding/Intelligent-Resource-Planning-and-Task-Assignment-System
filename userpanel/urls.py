from django.urls import path
from userpanel.views import UserDashboardView, SettingsView
from files.views import UploadFileView, ViewFilesView, DownloadFileView, DeleteFileView

urlpatterns = [
    path('dashboard/', UserDashboardView.as_view(), name='user_dashboard'),
    path('settings/', SettingsView.as_view(), name='settings'),
    path('upload/', UploadFileView.as_view(), name='upload_file'),
    path('files/', ViewFilesView.as_view(), name='view_files'),
    path('download/<int:pk>/', DownloadFileView.as_view(), name='download_file'),
    path('delete/<int:pk>/', DeleteFileView.as_view(), name='delete_file'),
]
