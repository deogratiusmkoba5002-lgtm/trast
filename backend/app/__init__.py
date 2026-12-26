from pathlib import Path

from flask import Flask

from .config import Config

FRONTEND = Path(__file__).resolve().parents[2] / "frontend"


def create_app(config=Config):
    app = Flask(__name__, static_folder=str(FRONTEND), static_url_path="")
    app.config.from_object(config)

    from .routes.health import bp as health
    from .routes.pages import bp as pages

    app.register_blueprint(health, url_prefix="/api")
    app.register_blueprint(pages)
    return app
