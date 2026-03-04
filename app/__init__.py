from sqlalchemy.exc import IntegrityError

from flask import Flask, jsonify, send_from_directory
from .extensions import db
from .services import NotFoundError, ValidationError
import os

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from .routes import book_bp
    app.register_blueprint(book_bp, url_prefix='/api')

    # Serve frontend
    @app.route('/')
    def index():
        return send_from_directory('static', 'index.html')
    
    @app.route('/static/<path:path>')
    def serve_static(path):
        return send_from_directory('static', path)

    @app.errorhandler(ValidationError)
    def handle_validation_error(e):
        return jsonify({"error": str(e)}), 400
    
    @app.errorhandler(NotFoundError)
    def handle_not_found(e):
        return jsonify({"error": str(e)}), 404
    
    @app.errorhandler(IntegrityError)
    def handle_integrity_error(e):
        # Rollback is critical to prevent transaction issues
        db.session.rollback()
        return jsonify({"error": "Database integrity error"}), 400

    return app