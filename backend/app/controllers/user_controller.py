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
            return jsonify({'message': 'No users found'}), 404  

    def create(self, data):
        try:
            new_user = User(
                name=data['name'],
                email=data['email']
            )
            db.session.add(new_user)
            db.session.commit()
            return jsonify(new_user.to_dict()), 201
        except IntegrityError:
            db.session.rollback()
            return jsonify({'error': 'User with this email already exists'}), 400


    