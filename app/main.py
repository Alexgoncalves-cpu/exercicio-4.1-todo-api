from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Store em memória. Zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


@app.get("/tarefas/{id}")
def obter(id: int):
    tarefa = _tarefas.get(id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="tarefa não encontrada")
    return tarefa


@app.get("/tarefas")
def listar():
    return list(_tarefas.values())


@app.put("/tarefas/{id}")
def atualizar(id: int, tarefa: TarefaUpdate):
    if id not in _tarefas:
        raise HTTPException(status_code=404, detail="tarefa não encontrada")
    atualizada = {"id": id, "titulo": tarefa.titulo, "concluida": tarefa.concluida}
    _tarefas[id] = atualizada
    return atualizada
