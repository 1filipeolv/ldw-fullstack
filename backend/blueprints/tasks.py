from flask import Blueprint, jsonify, request
from models.store import get_all_tasks, get_task_by_id, create_task
from models.task import TaskCreate
from pydantic import ValidationError

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")


@tasks_bp.get("/")
def list_tasks():
    """
    Lista todas as tarefas.
    ---
    tags:
      - Tarefas
    summary: Retorna a lista completa de tarefas
    parameters:
      - in: query
        name: priority
        schema:
          type: string
          enum: [low, medium, high]
        required: false
        description: Filtrar por prioridade
      - in: query
        name: done
        schema:
          type: boolean
        required: false
        description: Filtrar por status (true=concluídas, false=pendentes)
    responses:
      200:
        description: Lista de tarefas retornada com sucesso
        schema:
          type: object
          properties:
            tasks:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                  title:
                    type: string
                  description:
                    type: string
                  priority:
                    type: string
                  author:
                    type: string
                  done:
                    type: boolean
            total:
              type: integer
    """
    tasks = get_all_tasks()

    priority_filter = request.args.get("priority")
    done_filter = request.args.get("done")

    if priority_filter:
        tasks = [t for t in tasks if t.priority == priority_filter]

    if done_filter is not None:
        done_bool = done_filter.lower() == "true"
        tasks = [t for t in tasks if t.done == done_bool]

    return jsonify({
        "tasks": [t.model_dump() for t in tasks],
        "total": len(tasks)
    }), 200


@tasks_bp.get("/<int:task_id>")
def get_task(task_id):
    """
    Busca uma tarefa pelo ID.
    ---
    tags:
      - Tarefas
    summary: Retorna os detalhes de uma tarefa específica
    parameters:
      - in: path
        name: task_id
        type: integer
        required: true
        description: ID da tarefa a ser buscada
    responses:
      200:
        description: Tarefa encontrada
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            description:
              type: string
            priority:
              type: string
            author:
              type: string
            done:
              type: boolean
      404:
        description: Tarefa não encontrada
        schema:
          type: object
          properties:
            error:
              type: string
    """
    task = get_task_by_id(task_id)
    if not task:
        return jsonify({"error": f"Tarefa com id={task_id} não encontrada."}), 404
    return jsonify(task.model_dump()), 200


@tasks_bp.post("/")
def add_task():
    """
    Cria uma nova tarefa.
    ---
    tags:
      - Tarefas
    summary: Adiciona uma tarefa nova com validação via Pydantic
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
            - author
          properties:
            title:
              type: string
              minLength: 1
              maxLength: 100
              example: Revisar documentação
            description:
              type: string
              maxLength: 500
              example: Ler todos os endpoints do Swagger
            priority:
              type: string
              enum: [low, medium, high]
              example: high
            author:
              type: string
              minLength: 1
              maxLength: 50
              example: Maria
    responses:
      201:
        description: Tarefa criada com sucesso
        schema:
          type: object
          properties:
            message:
              type: string
            task:
              type: object
      422:
        description: Dados inválidos
        schema:
          type: object
          properties:
            error:
              type: string
            details:
              type: array
    """
    body = request.get_json(silent=True)
    if not body:
        return jsonify({"error": "Body JSON obrigatório."}), 400

    try:
        validated = TaskCreate(**body)
    except ValidationError as e:
        errors = [
            {"field": ".".join(str(x) for x in err["loc"]), "message": err["msg"]}
            for err in e.errors()
        ]
        return jsonify({"error": "Dados inválidos", "details": errors}), 422

    task = create_task(validated.model_dump())
    return jsonify({"message": "Tarefa criada com sucesso!", "task": task.model_dump()}), 201
