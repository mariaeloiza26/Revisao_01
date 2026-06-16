from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('sucesso/', views.sucesso, name='sucesso'),
    path('login/', views.login_usuario, name='login'),
    path('perfil/', views.perfil, name='perfil'),
]