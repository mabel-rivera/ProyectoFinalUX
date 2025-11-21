from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
import datetime
import os

from backend.models import db, User
from backend.validators import validate_name, validate_email, validate_password
from backend.export_users import export_users

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    if not data or not all(k in data for k in ('name', 'email', 'password')):
        return jsonify({"msg": "Required fields are missing"}), 400

    # Validate name format
    if not validate_name(data['name']):
        return jsonify({"msg": "Name must contain only letters"}), 400
        
    # Validate email format
    if not validate_email(data['email']):
        return jsonify({"msg": "Invalid email format"}), 400
        
    # Validate password length
    if not validate_password(data['password']):
        return jsonify({"msg": "Password must be between 5 and 10 characters"}), 400
        
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"msg": "Email is already registered"}), 400
        
    user = User(name=data['name'], email=data['email'])
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    # Export users after successful registration (non-fatal)
    try:
        # write files into the backend directory so they live alongside this script
        out_dir = os.path.abspath(os.path.dirname(__file__))
        export_users(out_dir=out_dir)
    except Exception:
        # non-fatal: if export fails, still return success for user creation
        pass
    
    return jsonify({"msg": "User created successfully"}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data:
        return jsonify({"msg": "Missing data"}), 400
        
    user = User.query.filter_by(email=data.get('email')).first()
    
    if not user or not user.check_password(data.get('password', '')):
        return jsonify({"msg": "Invalid credentials"}), 401
    
    expires = datetime.timedelta(hours=1)
    token = create_access_token(
        identity={"id": user.id, "email": user.email},
        expires_delta=expires
    )
    
    return jsonify({
        "token": token,
        "user": user.serialize
    })
