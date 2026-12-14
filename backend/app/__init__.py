from dotenv import load_dotenv
from flask import Flask
from app.models import db
from app.config import config

load_dotenv(override=True)
import os

def create_app():
    app = Flask(__name__)
    env = os.getenv('FLASK_ENV', 'production')
    app.config.from_object(config[env])

    @app.route("/")
    
    def health():
        return {"message": "API FINAL activada"}, 200 

    @app.route("/saludo")
    def saludo():
        return {"message": "Hola, bienvenido a la API FINAL de Gym Jaco"}, 200

    db.init_app(app)

    return app