from flask import Flask
from flask_cors import CORS


def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)

    # Lazily import and initialize DB to avoid side-effects when importing the
    # package (prevents debugpy RuntimeWarning when running submodules).
    with app.app_context():
        from .db.db import init_db

        init_db()

    # Import blueprints here so they are only imported when the app is created.
    from .api.health_check import bp as health_check
    from .api.auth import bp as auth

    app.register_blueprint(health_check, url_prefix="/api")
    app.register_blueprint(auth, url_prefix="/api/auth")

    return app