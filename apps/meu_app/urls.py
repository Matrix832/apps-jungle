from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('criar/', views.criar_evento, name='criar'),
    path('excluir/<int:pk>/', views.excluir_evento, name='excluir'),
    path('login/', auth_views.LoginView.as_view(template_name='meu_app/login.html'), name='login'),
    path('logout/', views.sair, name='logout'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('painel/', views.painel, name='painel'),
    path('painel-adm/', views.painel_adm, name='painel_adm'),
]