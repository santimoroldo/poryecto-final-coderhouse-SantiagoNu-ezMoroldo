from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import SignUpView, PerfilUpdateView
from .views import agregar_avatar

urlpatterns = [
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='accounts/logout.html'), name='logout'),
    path('registro/', SignUpView.as_view(), name='registro'),
    path('perfil/', PerfilUpdateView.as_view(), name='perfil'),
    path('agregar-avatar/', agregar_avatar, name='agregar_avatar'),
]