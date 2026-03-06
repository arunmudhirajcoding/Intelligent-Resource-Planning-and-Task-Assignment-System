import os
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from accounts.decorators import user_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.http import HttpResponse
from .models import FileModel, Project
from vm_management.models import VM
from .utils import encrypt_file, decrypt_file
from accounts.models import ActivityLog
from django.core.files.base import ContentFile

@method_decorator(user_required, name='dispatch')
class UploadFileView(LoginRequiredMixin, View):
    def get(self, request):
        vms = VM.objects.filter(status='available')
        return render(request, 'userpanel/upload.html', {'vms': vms})

    def post(self, request):
        project_type: str | None = request.POST.get('project_type')
        uploaded_file = request.FILES.get('file')
        vm_id = request.POST.get('vm')
        
        if not uploaded_file or not vm_id:
            messages.error(request, "Please select both a file and a VM.")
            return redirect('upload_file')

        vms = VM.objects.filter(status='available', pk=vm_id)
        if not vms.exists():
            messages.error(request, "Selected VM is no longer available.")
            return redirect('upload_file')
            
        selected_vm = vms.first()
        file_size: int = uploaded_file.size

        # Encrypt the file
        file_content = uploaded_file.read()
        encrypted_content = encrypt_file(file_content)
        
        # Save File
        file_name = uploaded_file.name
        encrypted_file = ContentFile(encrypted_content, name=file_name)
        
        file_instance = FileModel.objects.create(
            user=request.user,
            vm=selected_vm,
            file_name=file_name,
            encrypted_file_path=encrypted_file,
            file_size=file_size,
            status='pending'
        )

        # Create Project in pending status
        Project.objects.create(
            user=request.user,
            project_type=project_type,
            vm_assigned=selected_vm,
            status='pending'
        )
        
        ActivityLog.objects.create(user=request.user, action=f"Uploaded file (pending approval): {file_name}")
        messages.success(request, f"File uploaded and encrypted. Request sent to Admin for approval. Assigning to VM: {selected_vm.vm_name}")
        return redirect('view_files')

@method_decorator(user_required, name='dispatch')
class ViewFilesView(LoginRequiredMixin, View):
    def get(self, request):
        files = FileModel.objects.filter(user=request.user)
        return render(request, 'userpanel/view_files.html', {'files': files})

@method_decorator(user_required, name='dispatch')
class DownloadFileView(LoginRequiredMixin, View):
    def get(self, request, pk):
        file_instance = get_object_or_404(FileModel, pk=pk, user=request.user)
        
        if file_instance.status != 'approved':
            messages.error(request, "This file is pending approval or has been rejected.")
            return redirect('view_files')

        with file_instance.encrypted_file_path.open('rb') as f:
            encrypted_content = f.read()
        
        decrypted_content = decrypt_file(encrypted_content)
        
        response = HttpResponse(decrypted_content, content_type='application/octet-stream')
        response['Content-Disposition'] = f'attachment; filename="{file_instance.file_name}"'
        ActivityLog.objects.create(user=request.user, action=f"Downloaded file: {file_instance.file_name}")
        return response

@method_decorator(user_required, name='dispatch')
class DeleteFileView(LoginRequiredMixin, View):
    def get(self, request, pk):
        file_instance = get_object_or_404(FileModel, pk=pk, user=request.user)
        file_name = file_instance.file_name
        file_instance.delete()
        ActivityLog.objects.create(user=request.user, action=f"Deleted file: {file_name}")
        messages.success(request, f"File {file_name} deleted.")
        return redirect('view_files')
