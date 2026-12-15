from app.models.user import User
from app.models import db
from app.controllers import Controller
from flask import jsonify
from sqlalchemy.exc import IntegrityError

class UserController(Controller):
    def get_all(self):
        user_list = db.session.execute(db.select(User)).scalars().all()
        if user_list:
            return jsonify([user.to_dict() for user in user_list]), 200
        else:
            return jsonify({'message': 'No se encontraron Usuarios'}), 404  

    def create(self, data):
        try:
            new_user = User(
                username=data['username'],
                email=data['email'],
                password_hash=data['password_hash']
            )
            db.session.add(new_user)
            db.session.commit()
            return jsonify(new_user.to_dict()), 201
        except IntegrityError:
            db.session.rollback()
            return jsonify({'error': 'User with this email already exists'}), 400

    def show(self, user_id):
        user = db.session.get(User, user_id)
        if user:
            return jsonify(user.to_dict()), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404

    def update(self, user_id, data):
        user = db.session.get(User, user_id)
        if user:
            user.username = data.get('username', user.username)
            user.email = data.get('email', user.email)
            user.password_hash = data.get('password_hash', user.password_hash)
            db.session.commit()
            return jsonify(user.to_dict()), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404

    def destroy(self, user_id):
        user = db.session.get(User, user_id)
        if user:
            db.session.delete(user)
            db.session.commit()
            return jsonify({'message': 'Usuario eliminado exitosamente'}), 200
        else:
            return jsonify({'message': 'No se encontro el Usuario con ese id'}), 404
    