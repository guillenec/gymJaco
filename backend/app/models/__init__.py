from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .rol import Rol
from .user import User