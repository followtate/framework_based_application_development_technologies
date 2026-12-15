"""Представления для пользователей."""

from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView, UpdateView

from .forms import CustomUserCreationForm
from .models import User


class RegisterView(CreateView):
    """Регистрация нового пользователя."""

    form_class = CustomUserCreationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("register_done")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class RegisterDoneView(TemplateView):
    """Страница успешной регистрации."""

    template_name = "registration/register_done.html"


class ProfileView(LoginRequiredMixin, TemplateView):
    """Просмотр профиля текущего пользователя."""

    template_name = "users/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["user"] = self.request.user
        return context


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Редактирование профиля — только своего."""

    model = User
    fields = ("username", "email", "full_name")
    template_name = "users/profile_form.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        return self.request.user