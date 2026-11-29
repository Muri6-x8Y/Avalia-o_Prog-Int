from django.db import models


class Tarefa(models.Model):
    titulo = models.CharField(max_length=200)
    disciplina = models.CharField(max_length=100)
    prazo = models.DateField()
    prioridade = models.IntegerField(default=2)  # 1 = alta, 2 = média, 3 = baixa
    concluida = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
