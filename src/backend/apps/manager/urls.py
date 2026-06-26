from django.urls import path
from django.contrib.auth import views as auth_views

_login_view = auth_views.LoginView.as_view(
    template_name='admin/login.html',
    extra_context={'site_title': 'Login', 'site_header': 'Login'},
)

urlpatterns = [
    path("login/", _login_view, name="login"),
]
