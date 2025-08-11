from .main.app import create_app
from flask import Flask
from main.config import config_by_name


def test_create_app(config_var: str) -> Flask:
    app = create_app()
    conf = config_by_name[config_var]
    app.config.from_object(conf)
    return app


