from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="Título da tarefa")
    description: Optional[str] = Field(None, max_length=500, description="Descrição da tarefa")
    priority: Priority = Field(Priority.medium, description="Prioridade: low, medium ou high")
    author: str = Field(..., min_length=1, max_length=50, description="Nome do autor")


class Task(TaskCreate):
    id: int
    done: bool = False
