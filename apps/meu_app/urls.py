from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("criar/", views.criar_evento, name="criar_evento"),
    path("excluir/<int:pk>/", views.excluir_evento, name="excluir_evento"),
]