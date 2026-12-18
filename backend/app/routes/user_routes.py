from flask import Blueprint, request, jsonify
from app.controllers.user_controller import UserController

user_bp = Blueprint('user', __name__, url_prefix='/users')

@user_bp.route('/', methods=['GET'])
def get_all_users():
    user_controller = UserController()
    return user_controller.get_all()

@user_bp.route('/', methods=['POST'])
def create_user():
    user_controller = UserController()
    data = request.get_json()
    return user_controller.create(data)

@user_bp.route('/<int:user_id>', methods=['GET'])
def show_user(user_id):
    user_controller = UserController()
    return user_controller.show(user_id)

@user_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user_controller = UserController()
    data = request.get_json()
    return user_controller.update(data, user_id)

@user_bp.route('/<int:user_id>', methods=['DELETE'])
def destroy_user(user_id):
    user_controller = UserController()
    return user_controller.destroy(user_id)

