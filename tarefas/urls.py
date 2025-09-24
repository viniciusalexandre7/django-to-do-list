from django.urls import path
from . import views

app_name = "tarefas"

urlpatterns = [
    path("", views.index, name="index"),
    path("deletar/<int:tarefa_id>", views.deletar_tarefa, name="deletar_tarefa"),
    path("editar/<int:tarefa_id>", views.editar_tarefa, name="editar_tarefa")
]
