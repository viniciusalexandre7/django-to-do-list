from django.db import models

class Tarefa(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    status = models.BooleanField(default=False)
    data_adicionada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


# Create your models here.
