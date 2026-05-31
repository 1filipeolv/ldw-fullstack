import flet as ft
import requests

API_BASE = "http://localhost:5000/api/tasks"

PRIORITY_COLORS = {
    "high":   ft.colors.RED_400,
    "medium": ft.colors.ORANGE_400,
    "low":    ft.colors.GREEN_400,
}

PRIORITY_LABELS = {
    "high": "Alta",
    "medium": "Média",
    "low": "Baixa",
}


def main(page: ft.Page):
    page.title = "TaskFlow"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0f0f14"
    page.padding = 0
    page.fonts = {
        "Syne": "https://fonts.gstatic.com/s/syne/v22/8vIS7w4qzmVxsWxjBZRjr0FKM_04uQ.woff2",
    }
    page.theme = ft.Theme(font_family="Syne")
    page.window_width = 1000
    page.window_height = 720

    # ── State ──────────────────────────────────────────────
    tasks_data = []
    feedback_ref = ft.Ref[ft.Text]()

    # ── Task card builder ──────────────────────────────────
    def build_task_card(task):
        priority = task.get("priority", "medium")
        color = PRIORITY_COLORS.get(priority, ft.colors.BLUE_400)
        label = PRIORITY_LABELS.get(priority, priority)
        done = task.get("done", False)

        return ft.Container(
            content=ft.Row(
                controls=[
                    ft.Container(width=4, height=60, bgcolor=color, border_radius=2),
                    ft.Column(
                        controls=[
                            ft.Text(
                                task["title"],
                                size=15,
                                weight=ft.FontWeight.W_600,
                                color="#e8e8f0",
                                spans=[
                                    ft.TextSpan(
                                        " ✓" if done else "",
                                        ft.TextStyle(color=ft.colors.GREEN_400, size=13),
                                    )
                                ],
                            ),
                            ft.Text(
                                task.get("description") or "Sem descrição",
                                size=12,
                                color="#888899",
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    ft.Column(
                        controls=[
                            ft.Container(
                                content=ft.Text(label, size=11, color=color, weight=ft.FontWeight.W_600),
                                padding=ft.padding.symmetric(horizontal=8, vertical=3),
                                border=ft.border.all(1, color),
                                border_radius=20,
                            ),
                            ft.Text(f"por {task['author']}", size=11, color="#666677"),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.END,
                        spacing=4,
                    ),
                ],
                spacing=12,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            bgcolor="#1a1a24",
            border_radius=10,
            padding=ft.padding.symmetric(horizontal=16, vertical=12),
            margin=ft.margin.only(bottom=8),
            border=ft.border.all(1, "#2a2a38"),
        )

    # ── Task list ──────────────────────────────────────────
    tasks_column = ft.Column(scroll=ft.ScrollMode.AUTO, spacing=0, expand=True)
    loading_text = ft.Text("Carregando tarefas...", color="#666677", size=13)
    empty_text = ft.Text("Nenhuma tarefa encontrada.", color="#666677", size=13)

    def render_tasks():
        tasks_column.controls.clear()
        if not tasks_data:
            tasks_column.controls.append(empty_text)
        else:
            for t in tasks_data:
                tasks_column.controls.append(build_task_card(t))
        page.update()

    def load_tasks(e=None):
        tasks_column.controls.clear()
        tasks_column.controls.append(loading_text)
        page.update()
        try:
            r = requests.get(API_BASE, timeout=5)
            r.raise_for_status()
            tasks_data.clear()
            tasks_data.extend(r.json().get("tasks", []))
            render_tasks()
        except Exception as ex:
            tasks_column.controls.clear()
            tasks_column.controls.append(
                ft.Text(f"Erro ao carregar: {ex}", color=ft.colors.RED_400, size=13)
            )
            page.update()

    # ── Form ───────────────────────────────────────────────
    title_field = ft.TextField(
        label="Título *",
        hint_text="Ex: Revisar código",
        bgcolor="#1a1a24",
        border_color="#2a2a38",
        focused_border_color="#7c6af7",
        label_style=ft.TextStyle(color="#888899"),
        color="#e8e8f0",
        cursor_color="#7c6af7",
    )
    author_field = ft.TextField(
        label="Autor *",
        hint_text="Seu nome",
        bgcolor="#1a1a24",
        border_color="#2a2a38",
        focused_border_color="#7c6af7",
        label_style=ft.TextStyle(color="#888899"),
        color="#e8e8f0",
        cursor_color="#7c6af7",
    )
    desc_field = ft.TextField(
        label="Descrição",
        hint_text="Detalhes opcionais...",
        bgcolor="#1a1a24",
        border_color="#2a2a38",
        focused_border_color="#7c6af7",
        label_style=ft.TextStyle(color="#888899"),
        color="#e8e8f0",
        cursor_color="#7c6af7",
        multiline=True,
        min_lines=2,
        max_lines=3,
    )
    priority_dropdown = ft.Dropdown(
        label="Prioridade",
        options=[
            ft.dropdown.Option("low", "🟢  Baixa"),
            ft.dropdown.Option("medium", "🟠  Média"),
            ft.dropdown.Option("high", "🔴  Alta"),
        ],
        value="medium",
        bgcolor="#1a1a24",
        border_color="#2a2a38",
        focused_border_color="#7c6af7",
        label_style=ft.TextStyle(color="#888899"),
        color="#e8e8f0",
    )

    feedback_text = ft.Text(ref=feedback_ref, size=13, visible=False)

    def show_feedback(msg: str, success: bool):
        feedback_ref.current.value = msg
        feedback_ref.current.color = ft.colors.GREEN_400 if success else ft.colors.RED_400
        feedback_ref.current.visible = True
        page.update()

    def submit_task(e):
        # Clear previous feedback
        feedback_ref.current.visible = False

        if not title_field.value.strip():
            title_field.border_color = ft.colors.RED_400
            show_feedback("⚠  O campo Título é obrigatório.", False)
            return
        if not author_field.value.strip():
            author_field.border_color = ft.colors.RED_400
            show_feedback("⚠  O campo Autor é obrigatório.", False)
            return

        title_field.border_color = "#2a2a38"
        author_field.border_color = "#2a2a38"

        payload = {
            "title": title_field.value.strip(),
            "author": author_field.value.strip(),
            "description": desc_field.value.strip() or None,
            "priority": priority_dropdown.value,
        }

        try:
            r = requests.post(API_BASE + "/", json=payload, timeout=5)
            data = r.json()
            if r.status_code == 201:
                show_feedback(f"✅  Tarefa \"{payload['title']}\" criada com sucesso!", True)
                title_field.value = ""
                author_field.value = ""
                desc_field.value = ""
                priority_dropdown.value = "medium"
                load_tasks()
            else:
                details = data.get("details", [])
                msgs = "; ".join(f"{d['field']}: {d['message']}" for d in details)
                show_feedback(f"❌  Erro: {msgs or data.get('error', 'Desconhecido')}", False)
        except Exception as ex:
            show_feedback(f"❌  Falha na conexão: {ex}", False)

        page.update()

    # ── Layout ─────────────────────────────────────────────
    # Header
    header = ft.Container(
        content=ft.Row(
            controls=[
                ft.Row(
                    controls=[
                        ft.Container(
                            content=ft.Text("T", color="white", size=18, weight=ft.FontWeight.BOLD),
                            width=36, height=36,
                            bgcolor="#7c6af7",
                            border_radius=8,
                            alignment=ft.alignment.center,
                        ),
                        ft.Text("TaskFlow", size=20, weight=ft.FontWeight.W_700, color="#e8e8f0"),
                    ],
                    spacing=10,
                ),
                ft.Text("Gerenciador de Tarefas", size=13, color="#666677"),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        bgcolor="#12121a",
        padding=ft.padding.symmetric(horizontal=28, vertical=16),
        border=ft.border.only(bottom=ft.BorderSide(1, "#2a2a38")),
    )

    # Left: task list panel
    list_panel = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text("Tarefas", size=16, weight=ft.FontWeight.W_600, color="#e8e8f0"),
                        ft.IconButton(
                            icon=ft.icons.REFRESH_ROUNDED,
                            icon_color="#7c6af7",
                            tooltip="Atualizar lista",
                            on_click=load_tasks,
                            icon_size=20,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(color="#2a2a38", height=1),
                tasks_column,
            ],
            spacing=12,
            expand=True,
        ),
        expand=True,
        padding=24,
        bgcolor="#0f0f14",
    )

    # Right: form panel
    form_panel = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Nova Tarefa", size=16, weight=ft.FontWeight.W_600, color="#e8e8f0"),
                ft.Divider(color="#2a2a38", height=1),
                title_field,
                author_field,
                desc_field,
                priority_dropdown,
                feedback_text,
                ft.Container(height=4),
                ft.ElevatedButton(
                    text="Criar Tarefa",
                    on_click=submit_task,
                    bgcolor="#7c6af7",
                    color="white",
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=8),
                        padding=ft.padding.symmetric(vertical=14),
                    ),
                    width=float("inf"),
                    icon=ft.icons.ADD_TASK_ROUNDED,
                ),
            ],
            spacing=14,
        ),
        width=360,
        padding=24,
        bgcolor="#12121a",
        border=ft.border.only(left=ft.BorderSide(1, "#2a2a38")),
    )

    body = ft.Row(
        controls=[list_panel, form_panel],
        spacing=0,
        expand=True,
    )

    page.add(
        ft.Column(
            controls=[header, body],
            spacing=0,
            expand=True,
        )
    )

    load_tasks()


ft.app(target=main)
