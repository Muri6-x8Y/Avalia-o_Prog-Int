# API de Tarefas de Estudo

Projeto da avaliação 03 de Programação para Internet (UENP).

**Tema:** tarefas de estudo. A API, feita só com o Django (sem bibliotecas extras), gerencia tarefas com título, disciplina, prazo, prioridade e se estão concluídas. Uma página em `/` consome essa API com `fetch` e permite listar, cadastrar, concluir/reabrir e excluir tarefas sem recarregar.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

Depois acesse:

- Página: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

No Linux/macOS, troque o passo 2 por `source venv/bin/activate`.
No PowerShell, se o passo 2 for bloqueado, rode antes `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Admin

- Usuário: `murilo`
- Senha: `131331`

## Dados de teste

Foi enviado o arquivo `db.sqlite3` no repositório, já com tarefas cadastradas para teste.

## Rotas da API

| Método | URL                  | Descrição           | Respostas     |
|--------|----------------------|---------------------|---------------|
| GET    | `/api/tarefas/`      | Lista as tarefas    | 200           |
| POST   | `/api/tarefas/`      | Cadastra uma tarefa | 201, 400      |
| GET    | `/api/tarefas/<id>/` | Busca uma tarefa    | 200, 404      |
| PUT    | `/api/tarefas/<id>/` | Altera uma tarefa   | 200, 400, 404 |
| DELETE | `/api/tarefas/<id>/` | Exclui uma tarefa   | 204, 404      |

### Campos da tarefa

| Campo        | Tipo    | Observação                                 |
|--------------|---------|--------------------------------------------|
| `titulo`     | texto   | obrigatório, até 200 caracteres            |
| `disciplina` | texto   | obrigatório, até 100 caracteres            |
| `prazo`      | data    | obrigatório, formato `AAAA-MM-DD`          |
| `prioridade` | inteiro | 1 (alta), 2 (média, padrão) ou 3 (baixa)   |
| `concluida`  | boolean | padrão `false`                             |

### Exemplo de POST

```json
{
  "titulo": "Entregar trabalho final",
  "disciplina": "Programação para Internet",
  "prazo": "2026-12-02",
  "prioridade": 1
}
```