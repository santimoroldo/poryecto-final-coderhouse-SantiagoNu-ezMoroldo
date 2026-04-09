from django.views.generic import ListView, DetailView, TemplateView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post

# --- LEER (READ) ---
class PostList(ListView):
    model = Post
    template_name = "pages/post_list.html"
    context_object_name = "posts"

class PostDetail(DetailView):
    model = Post
    template_name = "pages/post_detail.html"

# --- ACERCA DE MÍ ---
class About(TemplateView):
    template_name = "pages/about.html"

# --- CREAR (CREATE) ---
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen'] 
    template_name = 'pages/post_form.html'
    success_url = reverse_lazy('post_list')
    def form_valid(self, form):
        form.instance.autor = self.request.user 
        return super().form_valid(form)

# --- ACTUALIZAR/EDITAR (UPDATE) ---
class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen'] 
    template_name = 'pages/post_form.html'
    success_url = reverse_lazy('post_list')

# --- BORRAR (DELETE) ---
class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'pages/post_confirm_delete.html'
    success_url = reverse_lazy('post_list')

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen']
    template_name = 'pages/post_form.html' # ¡La magia de Django: usamos el mismo HTML que para crear!
    success_url = '/pages/'

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'pages/post_confirm_delete.html' # Este HTML lo vamos a crear en el próximo paso
    success_url = '/pages/'    