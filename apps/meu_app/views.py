from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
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

def sair(request):
    logout(request)
    return redirect("home")

def cadastro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "meu_app/cadastro.html", {"form": form})

# PAINEL DO USUÁRIO - só vê os dele
@login_required(login_url='/login/')
def painel(request):
    # Se for ADM, manda pro painel de ADM
    if request.user.is_staff:
        return redirect('painel_adm')
    meus_eventos = Evento.objects.filter(criado_por=request.user).order_by("data")
    return render(request, "meu_app/painel.html", {"meus_eventos": meus_eventos})

# PAINEL DO ADM - vê TUDO
@login_required(login_url='/login/')
def painel_adm(request):
    if not request.user.is_staff:
        return redirect('painel')
    from django.contrib.auth.models import User
    todos_usuarios = User.objects.all()
    todos_eventos = Evento.objects.all().order_by("data")
    return render(request, "meu_app/painel_adm.html", {
        'todos_usuarios': todos_usuarios,
        'todos_eventos': todos_eventos
    })