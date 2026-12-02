from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Evento
from .forms import EventoForm

def home(request):
    eventos = Evento.objects.all().order_by("data")
    return render(request, "meu_app/home.html", {"eventos": eventos})

@login_required
def criar_evento(request):
    if request.method == "POST":
        form = EventoForm(request.POST)
        if form.is_valid():
            evento = form.save(commit=False)
            evento.criado_por = request.user
            evento.save()
            return redirect("home")
    else:
        form = EventoForm()
    return render(request, "meu_app/form.html", {"form": form})

@login_required
def excluir_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk, criado_por=request.user)
    evento.delete()
    return redirect("home")
