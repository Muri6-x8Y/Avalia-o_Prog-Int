from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/tarefas/", views.tarefas),
    path("api/tarefas/<int:id>/", views.tarefa_detalhe),
]
