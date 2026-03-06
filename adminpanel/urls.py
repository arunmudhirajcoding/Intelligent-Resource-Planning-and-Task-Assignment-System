from django.urls import path
from .views import AdminDashboardView, UserManagementView, UserActionView, PendingApprovalsView, FileApprovalActionView

urlpatterns = [
    path('dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('users/', UserManagementView.as_view(), name='user_management'),
    path('users/<int:pk>/<str:action>/', UserActionView.as_view(), name='user_action'),
    path('approvals/', PendingApprovalsView.as_view(), name='pending_approvals'),
    path('approvals/<int:pk>/<str:action>/', FileApprovalActionView.as_view(), name='approve_file'),
]
