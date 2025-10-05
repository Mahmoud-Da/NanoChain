from flask import Flask

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__)

    with app.app_context():
        # NOTE: Import and register the routes
        from . import routes

    return app
