# src/sgbu/app.py
from flask import Flask, jsonify
from .users import bp as users_bp
from .books import bp as books_bp
from .loans import bp as loans_bp
from .reports import bp as reports_bp

def create_app(config: dict = None):
    app = Flask(__name__)
    if config:
        app.config.update(config)

    # registrar blueprints
    app.register_blueprint(users_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(loans_bp)
    app.register_blueprint(reports_bp)

    @app.route("/")
    def index():
        return jsonify({
            "service": "SGBU - Biblioteca",
            "routes": [
                "/users",
                "/books",
                "/loans",
                "/reports"
            ],
            "version": "0.1.0"
        })

    return app

if __name__ == "__main__":
    # modo de desenvolvimento
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
