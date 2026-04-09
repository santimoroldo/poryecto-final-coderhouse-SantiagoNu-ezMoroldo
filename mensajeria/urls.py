from django.urls import path
from .views import MensajeCreateView, BandejaEntradaView

urlpatterns = [
    path('enviar/', MensajeCreateView.as_view(), name='enviar_mensaje'),
    path('bandeja/', BandejaEntradaView.as_view(), name='bandeja_entrada'),
]