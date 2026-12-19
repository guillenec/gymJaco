from app.models import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id', name='fk_users_rol_id'), nullable=False)
    activo = db.Column(db.String(1), nullable=False, default='S')
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    password_hash = db.Column(db.String(128), nullable=False)


    def __init__(self, username, email, password_hash, rol_id):
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.rol_id = rol_id

    def __repr__(self):
        return f'<User {self.username}> ,email: {self.email} ,fecha: {self.created_at}'

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
