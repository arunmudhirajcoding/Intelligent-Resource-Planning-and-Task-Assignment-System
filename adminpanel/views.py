from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from accounts.decorators import admin_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from accounts.models import CustomUser, ActivityLog
from vm_management.models import VM
from files.models import FileModel, Project

@method_decorator(admin_required, name='dispatch')
class AdminDashboardView(LoginRequiredMixin, View):
    def get(self, request):
        total_users = CustomUser.objects.filter(role='user').count()
        total_vms = VM.objects.count()
        allocated_vms = VM.objects.filter(status='allocated').count()
        free_vms = total_vms - allocated_vms
        
        recent_activities = ActivityLog.objects.order_by('-timestamp')[:10]
        
        context = {
            'total_users': total_users,
            'total_vms': total_vms,
            'allocated_vms': allocated_vms,
            'free_vms': free_vms,
            'recent_activities': recent_activities,
        }
        return render(request, 'adminpanel/dashboard.html', context)

@method_decorator(admin_required, name='dispatch')
class UserManagementView(LoginRequiredMixin, View):
    def get(self, request):
        users = CustomUser.objects.filter(role='user')
        return render(request, 'adminpanel/user_management.html', {'users': users})

@method_decorator(admin_required, name='dispatch')
class UserActionView(LoginRequiredMixin, View):
    def get(self, request, pk, action):
        user = get_object_or_404(CustomUser, pk=pk)
        match action:
            case 'activate':
                user.is_active = True
                messages.success(request, f"User {user.email} activated.")
            case 'deactivate':
                user.is_active = False
                messages.success(request, f"User {user.email} deactivated.")
            case 'delete':
                user.delete()
                messages.success(request, f"User deleted.")
                return redirect('user_management')
        user.save()
        return redirect('user_management')

@method_decorator(admin_required, name='dispatch')
class PendingApprovalsView(LoginRequiredMixin, View):
    def get(self, request):
        pending_files = FileModel.objects.filter(status='pending').order_by('-upload_time')
        return render(request, 'adminpanel/file_approvals.html', {'pending_files': pending_files})

@method_decorator(admin_required, name='dispatch')
class FileApprovalActionView(LoginRequiredMixin, View):
    def get(self, request, pk, action):
        file_instance = get_object_or_404(FileModel, pk=pk)
        
        # Also find the associated project request
        project_instance = Project.objects.filter(
            user=file_instance.user, 
            vm_assigned=file_instance.vm,
            status='pending'
        ).first()

        if action == 'approve':
            file_instance.status = 'approved'
            if project_instance:
                project_instance.status = 'approved'
            messages.success(request, f"File {file_instance.file_name} approved.")
            ActivityLog.objects.create(user=request.user, action=f"Approved file: {file_instance.file_name} for {file_instance.user.email}")
        elif action == 'reject':
            file_instance.status = 'rejected'
            if project_instance:
                project_instance.status = 'rejected'
            messages.warning(request, f"File {file_instance.file_name} rejected.")
            ActivityLog.objects.create(user=request.user, action=f"Rejected file: {file_instance.file_name} for {file_instance.user.email}")
        
        file_instance.save()
        if project_instance:
            project_instance.save()
            
        return redirect('pending_approvals')
