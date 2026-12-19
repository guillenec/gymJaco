from app.models.user import User
from app.models.rol import Rol
from app.models import db
from app.controllers import Controller
from flask import jsonify
from sqlalchemy.exc import IntegrityError

class UserController(Controller):

    @staticmethod
    def get_all():
        user_list = db.session.execute(db.select(User)).scalars().all()
        if user_list:
            return jsonify([user.to_dict() for user in user_list]), 200
        else:
            return jsonify({'message': 'No se encontraron Usuarios'}), 404  

    @staticmethod
    def create(data):
        try:
            rol_id = db.session.scalar(db.select(Rol.id).where(Rol.nombre == 'usuario'))
            if rol_id is None:
                return jsonify({'error': 'No está configurado el rol usuario'}), 500
            new_user = User(
                username=data['username'],
                email=data['email'],
                password_hash=data['password_hash'],
                rol_id=rol_id
            )
            db.session.add(new_user)
            db.session.commit()
            return jsonify(new_user.to_dict()), 201
        except IntegrityError:
            db.session.rollback()
            return jsonify({'error': 'User with this email already exists'}), 400

    @staticmethod
    def show(user_id):
        user = db.session.get(User, user_id)
        if user:
            return jsonify(user.to_dict()), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404

    @staticmethod
    def update(data, user_id):
        user = db.session.get(User, user_id)
        if user:
            user.username = data.get('username', user.username)
            user.email = data.get('email', user.email)
            user.password_hash = data.get('password_hash', user.password_hash)
            db.session.commit()
            return jsonify(user.to_dict()), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404

    @staticmethod
    def destroy(user_id):
        user = db.session.get(User, user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
            return jsonify({'message': 'Usuario eliminado exitosamente'}), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404
