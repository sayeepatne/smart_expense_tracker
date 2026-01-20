from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/auth/signup', methods=['POST'])
def signup():
    data = request.json
    hashed_pw = generate_password_hash(data['password'])
    
    
    new_user = User(
        name=data['name'], 
        email_id=data['email'],
        password=hashed_pw, 
        contact_number=data.get('contact')
    )
    
    db.session.add(new_user)
    db.session.commit()
    # INSERT INTO user (name, email_id, password, contact_number)
    return jsonify({"message": "User registered successfully"}), 201

@user_bp.route('/auth/signin', methods=['POST'])
def signin():
    data = request.json
    user = User.query.filter_by(emailId=data['email']).first()
    #SELECT id, name, email_id, password, contact_number
    
    if user and check_password_hash(user.password, data['password']):
       
        return jsonify({"message": "Login successful", "userId": user.id}), 200
    return jsonify({"error": "Invalid credentials"}), 401