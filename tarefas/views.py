import json
from datetime import date

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Tarefa


def tarefa_para_dict(tarefa):
    return {
        "id": tarefa.id,
        "titulo": tarefa.titulo,
        "disciplina": tarefa.disciplina,
        "prazo": tarefa.prazo.isoformat(),
        "prioridade": tarefa.prioridade,
        "concluida": tarefa.concluida,
    }


def validar(dados, exigir_obrigatorios):
    """Valida os dados recebidos. Devolve (dados_limpos, erro)."""
    if not isinstance(dados, dict):
        return None, "O corpo deve ser um objeto JSON."

    if exigir_obrigatorios:
        for campo in ["titulo", "disciplina", "prazo"]:
            valor = dados.get(campo)
            if valor is None or str(valor).strip() == "":
                return None, f"O campo {campo} é obrigatório."

    limpos = {}

    for campo, maximo in [("titulo", 200), ("disciplina", 100)]:
        if campo in dados:
            valor = dados[campo]
            if not isinstance(valor, str) or valor.strip() == "":
                return None, f"O campo {campo} deve ser um texto não vazio."
            if len(valor.strip()) > maximo:
                return None, f"O campo {campo} aceita no máximo {maximo} caracteres."
            limpos[campo] = valor.strip()

    if "prazo" in dados:
        try:
            limpos["prazo"] = date.fromisoformat(dados["prazo"])
        except (TypeError, ValueError):
            return None, "O campo prazo deve ser uma data no formato AAAA-MM-DD."

    if "prioridade" in dados:
        p = dados["prioridade"]
        if isinstance(p, bool) or not isinstance(p, int) or p not in (1, 2, 3):
            return None, "O campo prioridade deve ser 1, 2 ou 3."
        limpos["prioridade"] = p

    if "concluida" in dados:
        if not isinstance(dados["concluida"], bool):
            return None, "O campo concluida deve ser true ou false."
        limpos["concluida"] = dados["concluida"]

    return limpos, None


@csrf_exempt
def tarefas(request):
    if request.method == "GET":
        lista = []
        for tarefa in Tarefa.objects.all().order_by("prazo"):
            lista.append(tarefa_para_dict(tarefa))
        return JsonResponse({"tarefas": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except ValueError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        limpos, erro = validar(dados, exigir_obrigatorios=True)
        if erro:
            return JsonResponse({"erro": erro}, status=400)

        tarefa = Tarefa.objects.create(**limpos)
        return JsonResponse(tarefa_para_dict(tarefa), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def tarefa_detalhe(request, id):
    try:
        tarefa = Tarefa.objects.get(id=id)
    except Tarefa.DoesNotExist:
        return JsonResponse({"erro": "Tarefa não encontrada."}, status=404)

    if request.method == "GET":
        return JsonResponse(tarefa_para_dict(tarefa))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except ValueError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        limpos, erro = validar(dados, exigir_obrigatorios=False)
        if erro:
            return JsonResponse({"erro": erro}, status=400)

        for campo, valor in limpos.items():
            setattr(tarefa, campo, valor)
        tarefa.save()
        return JsonResponse(tarefa_para_dict(tarefa))

    if request.method == "DELETE":
        tarefa.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "tarefas/index.html")
