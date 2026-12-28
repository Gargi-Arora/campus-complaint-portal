from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from complaints import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]