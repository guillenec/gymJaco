from dotenv import load_dotenv
from flask import Flask
from app.models import db
from app.config import config
from app.routes.user_routes import user_bp
from flask_migrate import Migrate

load_dotenv(override=True)
import os
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    env = os.getenv('FLASK_ENV', 'production')
    app.config.from_object(config[env])

    @app.route("/")
    
    def health():
        return {"message": "API FINAL activada"}, 200 

    db.init_app(app)
    migrate.init_app(app, db)
    
    app.register_blueprint(user_bp)

    return app
