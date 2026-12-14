import os
from dotenv import load_dotenv

load_dotenv(override=True)

class Config:
    FLASK_ENV = os.getenv('FLASK_ENV', 'production')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'supersecreto')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config: dict[str, Any] = {
    'development': DevelopmentConfig,
    'production': ProductionConfig
}