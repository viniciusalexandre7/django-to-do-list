from .models import Tarefa
from .forms import TarefaForm
from django.shortcuts import render
from django.http import HttpRequest, HttpResponseRedirect, Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse

def index(request:HttpRequest):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse("tarefas:index"))

    lista_de_tarefas = Tarefa.objects.all().order_by("id")
    form = TarefaForm()
    context = {"tarefas": lista_de_tarefas, "form": form}
    return render(request, "tarefas/index.html", context)

def deletar_tarefa(request:HttpRequest, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id = tarefa_id)
    if request.method == 'POST':
        tarefa.delete()
    return HttpResponseRedirect(reverse("tarefas:index"))

def editar_tarefa(request:HttpRequest, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id = tarefa_id)
    tarefas = Tarefa.objects.all().order_by("id")

    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse("tarefas:index"))

    form = TarefaForm(instance=tarefa)   

    context = {
        "tarefa": tarefa,
        "tarefas": tarefas,
        "form": form,
        "modo": "editar"
    }
    return render(request, "tarefas/index.html", context)

# Create your views here.
