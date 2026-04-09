from django.db import models
from django.contrib.auth.models import User

class Mensaje(models.Model):
    # Quién envía el mensaje (related_name ayuda a que Django no se confunda con el destinatario)
    remitente = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_enviados')
    
    # Quién recibe el mensaje
    destinatario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_recibidos')
    
    # El texto del mensaje
    contenido = models.TextField()
    
    # La fecha y hora exacta en que se mandó (se pone sola automáticamente)
    fecha_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Esto ordena los mensajes para que los más nuevos aparezcan arriba
        ordering = ['-fecha_envio']

    def __str__(self):
        return f"Mensaje de {self.remitente} para {self.destinatario}"