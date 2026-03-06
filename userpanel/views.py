from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from accounts.decorators import user_required
from django.utils.decorators import method_decorator
from files.models import FileModel, Project
from accounts.models import CustomUser

@method_decorator(user_required, name='dispatch')
class UserDashboardView(LoginRequiredMixin, View):
    def get(self, request):
        files = FileModel.objects.filter(user=request.user)
        projects = Project.objects.filter(user=request.user)
        
        context = {
            'total_files': files.count(),
            'total_projects': projects.count(),
            'files': files.order_by('-upload_time')[:5],
            'projects': projects,
        }
        return render(request, 'userpanel/dashboard.html', context)

@method_decorator(user_required, name='dispatch')
class SettingsView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'userpanel/settings.html', {'user': request.user})
        
    def post(self, request):
        name: str | None = request.POST.get('name')
        mobile: str | None = request.POST.get('mobile')
        address: str | None = request.POST.get('address')
        location: str | None = request.POST.get('location')
        
        user = request.user
        user.name = name
        user.mobile = mobile
        user.address = address
        user.location = location
        user.save()
        
        messages.success(request, "Profile updated successfully.")
        return redirect('settings')
