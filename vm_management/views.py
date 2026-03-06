from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from accounts.decorators import admin_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from vm_management.models import VM

@method_decorator(admin_required, name='dispatch')
class VMListView(LoginRequiredMixin, View):
    def get(self, request):
        vms = VM.objects.all()
        return render(request, 'adminpanel/vm_list.html', {'vms': vms})

@method_decorator(admin_required, name='dispatch')
class VMCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'adminpanel/vm_form.html')

    def post(self, request):
        name: str | None = request.POST.get('name')
        cpu: str | None = request.POST.get('cpu')
        ram: str | None = request.POST.get('ram')
        disk: str | None = request.POST.get('disk')
        network: str | None = request.POST.get('network')
        
        VM.objects.create(
            vm_name=name,
            cpu=cpu,
            ram=ram,
            disk=disk,
            network=network,
            created_by=request.user
        )
        messages.success(request, f"VM {name} created successfully.")
        return redirect('vm_management')

@method_decorator(admin_required, name='dispatch')
class VMDeleteView(LoginRequiredMixin, View):
    def get(self, request, pk):
        vm = get_object_or_404(VM, pk=pk)
        vm_name = vm.vm_name
        vm.delete()
        messages.success(request, f"VM {vm_name} deleted.")
        return redirect('vm_management')
