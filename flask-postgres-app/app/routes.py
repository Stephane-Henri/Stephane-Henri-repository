from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from .models import db, User

bp = Blueprint('main', __name__)

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password_hash, password):
        session['username'] = username
        return jsonify({'message': 'Login successful'}), 200
    return jsonify({'message': 'Invalid credentials'}), 401

@bp.route('/users', methods=['GET'])
def get_users():
    if 'username' not in session:
        return jsonify({'message': 'Unauthorized'}), 401
    users = User.query.all()
    usernames = [u.username for u in users]
    return jsonify({'users': usernames}), 200

@bp.route('/logout', methods=['POST'])
def logout():
    session.pop('username', None)
    return jsonify({'message': 'Logged out'}), 200