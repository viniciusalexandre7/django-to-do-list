from django.shortcuts import render
from .models import Tarefa
from django.http import HttpRequest, HttpResponseRedirect, Http404
from django.urls import reverse

def index(request:HttpRequest):
    return render(request, "tarefas/index.html")


# Create your views here.
