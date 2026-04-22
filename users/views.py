from typing import Any
from django.contrib.auth import  login
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.views.generic import DetailView, CreateView
from users.forms import  RegisterForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "users/register.html"
    success_url = reverse_lazy("post_list")

    def form_valid(self, form):
        user = form.save()
        
        login(self.request, user)
        return super().form_valid(form)


class LoginView(LoginView):
    template_name = "users/login.html"
    redirect_authenticated_user = True


class LogoutView(LogoutView):
    next_page = reverse_lazy("post_list")




class GetProfileView(DetailView):
    model = User
    template_name = "users/user_detail.html"
    context_object_name = "user"
    # service_class = PostObjectsService()

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:

        return super().get_context_data(**kwargs)

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        return super().get(request, *args, **kwargs)