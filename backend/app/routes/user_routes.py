from flask import Blueprint, request, jsonify
from app.controllers.user_controller import UserController

user_bp = Blueprint('user', __name__, url_prefix='/users')

@user_bp.route('/', methods=['GET'])
def get_all_users():
    user_controller = UserController()
    return user_controller.get_all()

