# TaskFlow 📋

Aplicação full stack para gerenciamento de tarefas com **Flask**, **Flet** e **Tailwind CSS**.

## 📁 Estrutura do Projeto

```
taskflow/
├── backend/              # API REST com Flask
│   ├── blueprints/
│   │   └── tasks.py      # Blueprint com endpoints documentados
│   ├── models/
│   │   ├── task.py       # Modelos Pydantic
│   │   └── store.py      # Armazenamento em memória
│   ├── app.py            # App factory + Swagger
│   └── requirements.txt
│
├── frontend/             # Interface desktop com Flet
│   ├── main.py           # App Flet (lista + formulário)
│   └── requirements.txt
│
└── landing/              # Landing page estática
    └── index.html        # HTML + Tailwind CSS
```

## ⚙️ Como Executar

### Pré-requisitos
- Python 3.11+

### 1. Backend (Flask)

```bash
cd backend
pip install -r requirements.txt
python app.py
```

- API: http://localhost:5000
- Swagger UI: http://localhost:5000/docs/

### 2. Frontend (Flet)

Em outro terminal:

```bash
cd frontend
pip install -r requirements.txt
python main.py
```

> ⚠️ O backend deve estar rodando antes de iniciar o frontend.

### 3. Landing Page

Abra `landing/index.html` diretamente no navegador (duplo clique ou `open landing/index.html`).

---

## 🔌 Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/api/tasks/` | Lista todas as tarefas (filtros: `?priority=` e `?done=`) |
| GET | `/api/tasks/<id>` | Retorna uma tarefa por ID |
| POST | `/api/tasks/` | Cria uma nova tarefa (validado com Pydantic) |

### Exemplo POST

```json
{
  "title": "Revisar código",
  "author": "Maria",
  "description": "Checar todos os endpoints",
  "priority": "high"
}
```

---

## 🛠 Tecnologias

- **Flask 3** — Backend / API REST
- **Blueprints** — Organização modular
- **Flasgger** — Swagger UI automático
- **Pydantic v2** — Validação de dados no POST
- **Flask-CORS** — Suporte a CORS
- **Flet** — Interface desktop em Python
- **Tailwind CSS** — Estilização da landing page
