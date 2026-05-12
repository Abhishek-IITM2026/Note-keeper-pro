
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_security import Security, SQLAlchemyUserDatastore
from flask_security.utils import hash_password, verify_password

from config import Config
from models import db, User, Role
from routes import api

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)

db.init_app(app)

user_datastore = SQLAlchemyUserDatastore(db, User, Role)
security = Security(app, user_datastore, register_blueprint=False)

app.register_blueprint(api, url_prefix='/api')

@app.route('/')
def home():
    return {'message': 'Notes Keeper API Running'}

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'message': 'Email and password are required'}), 400

    if user_datastore.find_user(email=email):
        return jsonify({'message': 'An account with this email already exists'}), 409

    user_datastore.create_user(
        email=email,
        password=hash_password(password),
        active=True
    )
    db.session.commit()

    return jsonify({'message': 'Account created'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    user = user_datastore.find_user(email=data.get('email'))

    if not user or not verify_password(data.get('password', ''), user.password):
        return jsonify({'message': 'Invalid credentials'}), 401

    return jsonify({
        'response': {
            'user': {
                'authentication_token': user.get_auth_token()
            }
        }
    })

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
