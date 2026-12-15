from dotenv import load_dotenv
from flask import Flask
from app.models import db
from app.config import config
from app.routes.user_routes import user_bp

load_dotenv(override=True)
import os

def create_app():
    app = Flask(__name__)
    app.register_blueprint(user_bp)
    env = os.getenv('FLASK_ENV', 'production')
    app.config.from_object(config[env])

    @app.route("/")
    
    def health():
        return {"message": "API FINAL activada"}, 200 

    db.init_app(app)
    app.register_blueprint(user_bp)

    return app
