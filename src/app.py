from flask import Flask
from config.flask_config import Config


def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Register webhook routes
    from webhook_handler import webhook_bp
    app.register_blueprint(webhook_bp)

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000)