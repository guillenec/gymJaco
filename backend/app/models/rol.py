from app.models import db

class Rol(db.Model):
    __tablename__ = 'roles'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    activo = db.Column(db.String(1), nullable=False, default='S')
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    def __init__(self, nombre):
        self.nombre = nombre

    def __repr__(self):
        return f'<Rol {self.nombre}> ,fecha: {self.created_at}'

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }