from flask import Flask
from flask_cors import CORS
from flasgger import Swagger

from blueprints.tasks import tasks_bp


def create_app():
    app = Flask(__name__)
    CORS(app)

    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": "apispec",
                "route": "/apispec.json",
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/",
    }

    swagger_template = {
        "swagger": "2.0",
        "info": {
            "title": "TaskFlow API",
            "description": "API REST para gerenciamento de tarefas — desenvolvida com Flask, Blueprints e Pydantic.",
            "version": "1.0.0",
            "contact": {
                "name": "TaskFlow",
            },
        },
        "basePath": "/",
        "schemes": ["http"],
        "consumes": ["application/json"],
        "produces": ["application/json"],
    }

    Swagger(app, config=swagger_config, template=swagger_template)

    app.register_blueprint(tasks_bp)

    @app.get("/")
    def index():
        return {"message": "TaskFlow API está rodando 🚀", "docs": "/docs/"}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
