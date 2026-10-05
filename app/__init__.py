from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from flask_wtf.csrf import CSRFProtect


db = SQLAlchemy()
csrf = CSRFProtect()

from app.routes.auth import auth_bp
from app.routes.public import public_bp
from app.routes.app import app_bp

def create_app():
    app = Flask(__name__)
    
    secret_key = os.getenv("SECRET_KEY")

    if not secret_key:
        raise RuntimeError("SECRET_KEY is not configured")

    db_url = os.environ.get("DATABASE_URL", "sqlite:///bank.db")

    if db_url and db_url.startswith("postgres://") :
        db_url = db_url.replace("postgres://" , "postgresql://" ,1)

    app.config["SECRET_KEY"] = secret_key
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///bank.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    
    @app.after_request
    def add_security_headers(response):
    	response.headers["X-Content-Type-Options"] = "nosniff"
    	response.headers["X-Frame-Options"] = "SAMEORIGIN"
    	response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    	return response

    db.init_app(app)
    csrf.init_app(app)
    
    

    app.register_blueprint(auth_bp)
    app.register_blueprint(public_bp)
    #app.register_blueprint(app_bp)

    with app.app_context():
        db.create_all()

    return app
