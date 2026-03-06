from django.urls import path
from .views import VMListView, VMCreateView, VMDeleteView

urlpatterns = [
    path('list/', VMListView.as_view(), name='vm_management'),
    path('create/', VMCreateView.as_view(), name='vm_create'),
    path('delete/<int:pk>/', VMDeleteView.as_view(), name='vm_delete'),
]
