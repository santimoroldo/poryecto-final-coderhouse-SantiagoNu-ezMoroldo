from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Mensaje

# --- VISTA PARA ENVIAR UN MENSAJE ---
class MensajeCreateView(LoginRequiredMixin, CreateView):
    model = Mensaje
    fields = ['destinatario', 'contenido'] 
    template_name = 'mensajeria/mensaje_form.html'
    success_url = reverse_lazy('bandeja_entrada') 

    # Esto asigna automáticamente como remitente al usuario que está logueado
    def form_valid(self, form):
        form.instance.remitente = self.request.user
        return super().form_valid(form)

# --- VISTA PARA LEER LOS MENSAJES (Bandeja de entrada) ---
class BandejaEntradaView(LoginRequiredMixin, ListView):
    model = Mensaje
    template_name = 'mensajeria/bandeja_entrada.html'
    context_object_name = 'mensajes'

    def get_queryset(self):
        return Mensaje.objects.filter(destinatario=self.request.user)