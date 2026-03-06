from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm
from .models import CustomUser, ActivityLog

class RegisterView(View):
    def get(self, request):
        form = UserRegistrationForm()
        return render(request, 'accounts/register.html', {'form': form})

    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            ActivityLog.objects.create(user=user, action="User registered")
            messages.success(request, "Registration successful. Please login.")
            return redirect('login')
        return render(request, 'accounts/register.html', {'form': form})

class LoginView(View):

    def get(self, request):
        form = UserLoginForm()
        return render(request, 'accounts/login.html', {'form': form})

    def post(self, request):
        form = UserLoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)

                ActivityLog.objects.create(user=user, action="User logged in")

                messages.success(request, f"Welcome {user.email}! Login Successful 🎉")

                match user.role:
                    case 'admin':
                        return redirect('admin_dashboard')
                    case _:
                        return redirect('user_dashboard')

            else:
                messages.error(request, "Invalid email or password ❌")

        return render(request, 'accounts/login.html', {'form': form})
class LogoutView(View):
    def get(self, request):
        if request.user.is_authenticated:
            ActivityLog.objects.create(user=request.user, action="User logged out")
            logout(request)
        return redirect('login')
