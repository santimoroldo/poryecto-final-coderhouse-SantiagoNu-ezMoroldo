from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView, UpdateView 
from django.urls import reverse_lazy
from .models import Avatar
from .forms import AvatarForm

# --- VISTA PARA REGISTRARSE ---
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'accounts/registro.html'

# --- VISTA PARA EDITAR EL PERFIL ---
class PerfilUpdateView(UpdateView):
    model = Avatar
    fields = ['imagen', 'descripcion', 'enlace']
    template_name = 'accounts/perfil.html'
    success_url = reverse_lazy('post_list') 

    def get_object(self):
        avatar, created = Avatar.objects.get_or_create(user=self.request.user)
        return avatar
    
@login_required
def agregar_avatar(request):
  
    avatar, creado = Avatar.objects.get_or_create(user=request.user)

    if request.method == 'POST':
       
        form = AvatarForm(request.POST, request.FILES, instance=avatar)
        if form.is_valid():
            form.save()
            return redirect('perfil') 
    else:
     
        form = AvatarForm(instance=avatar)

    return render(request, 'accounts/agregar_avatar.html', {'form': form})    
