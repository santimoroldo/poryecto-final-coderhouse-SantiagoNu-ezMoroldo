from django.urls import path
from .views import PostList, PostDetail, About, PostCreateView, PostUpdateView, PostDeleteView

urlpatterns = [
    path('', PostList.as_view(), name='post_list'),
    path('about/', About.as_view(), name='about'),
    path('nuevo/', PostCreateView.as_view(), name='post_crear'),
    path('editar/<int:pk>/', PostUpdateView.as_view(), name='post_editar'),
    path('borrar/<int:pk>/', PostDeleteView.as_view(), name='post_borrar'),
    path('<int:pk>/', PostDetail.as_view(), name='post_detail'),
    
]