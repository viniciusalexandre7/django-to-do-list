from .models import Tarefa
from .forms import TarefaForm
from django.shortcuts import render
from django.http import HttpRequest, HttpResponseRedirect, Http404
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

# Create your views here.
