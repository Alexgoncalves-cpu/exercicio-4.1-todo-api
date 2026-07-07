# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Alexgoncalves-cpu
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list** — gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e
PUT (atualizar), seguindo o contrato do [tutorial_4.1.md](tutorial_4.1.md#3-contrato-da-api-obrigatório--o-autograder-depende-disto).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` |

## Exemplos de uso com curl

```bash
curl -s http://localhost:8000/health

curl -s -X POST http://localhost:8000/tarefas \
  -H "Content-Type: application/json" -d '{"titulo":"estudar APIs"}'

curl -s http://localhost:8000/tarefas/1

curl -s http://localhost:8000/tarefas

curl -s -X PUT http://localhost:8000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo":"estudar APIs REST","concluida":true}'
```

## Decisões de implementação

Store em memória com um `dict[int, dict]` indexado pelo `id` da tarefa e um
contador `_proximo_id` que autoincrementa a cada `POST`, começando em `1`. O
`PUT` substitui integralmente `titulo` e `concluida` da tarefa existente. Em
`GET /tarefas/{id}` e `PUT /tarefas/{id}`, se o `id` não existir no store, a
API responde `404` via `HTTPException`.
