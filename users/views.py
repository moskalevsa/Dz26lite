from django.contrib.admindocs.views import TemplateDetailView
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from users.forms import RegistrationForm, LoginForm, RoleForm
from django.urls import reverse_lazy


class MainView(TemplateView):
    template_name = "users/main.html"

class UserListView(ListView):
    model = User
    users = User.objects.all()
    template_name = 'users/user_list.html'
    context_object_name = 'users'


class RegistrationView(CreateView):
    model = User
    form_class = RegistrationForm
    context_object_name = 'user'
    success_url = reverse_lazy('users:main')


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('users:manage_user')
    form = LoginForm()
    return render(request, 'users/login.html', {'form': form})

