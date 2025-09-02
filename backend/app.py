from flask import Flask, jsonify
from extensions import db   # import db from extensions
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:root123@db:5432/deep_coral'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize db
    db.init_app(app)

    # Import models AFTER db is initialized
    from models import User

    @app.route('/')
    def home():
        return jsonify({"message": "Flask + Postgres + PostGIS is running!"})

    @app.route('/users')
    def get_users():
        users = User.query.all()
        return jsonify([u.to_dict() for u in users])

    return app

# Run app
if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
