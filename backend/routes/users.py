from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from backend.models import User

users_bp = Blueprint('users', __name__)


@users_bp.route('/perfil', methods=['GET'])
@jwt_required()
def perfil():
    current_user = get_jwt_identity()
    user = User.query.get(current_user['id'])
    
    if not user:
        return jsonify({"msg": "User not found"}), 404
        
    return jsonify(user.serialize)
