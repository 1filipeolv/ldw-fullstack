from models.task import Task

# In-memory storage
_tasks: list[Task] = [
    Task(id=1, title="Estudar Flask", description="Revisar Blueprints e Swagger", priority="high", author="Ana", done=False),
    Task(id=2, title="Criar landing page", description="Usar Tailwind CSS", priority="medium", author="Bruno", done=True),
    Task(id=3, title="Testar Flet", description="Montar formulário e lista", priority="high", author="Carlos", done=False),
    Task(id=4, title="Escrever README", description="Documentar instruções de execução", priority="low", author="Ana", done=False),
]
_next_id = 5


def get_all_tasks() -> list[Task]:
    return _tasks


def get_task_by_id(task_id: int) -> Task | None:
    return next((t for t in _tasks if t.id == task_id), None)


def create_task(data: dict) -> Task:
    global _next_id
    task = Task(id=_next_id, **data)
    _tasks.append(task)
    _next_id += 1
    return task


def mark_done(task_id: int) -> Task | None:
    task = get_task_by_id(task_id)
    if task:
        task.done = True
    return task
