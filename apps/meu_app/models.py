from django.db import models
from django.contrib.auth.models import User

class Evento(models.Model):
    nome = models.CharField(max_length=100)
    data = models.DateField()
    local = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    vagas = models.IntegerField(default=50)
    criado_por = models.ForeignKey(User, on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
