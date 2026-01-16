from flask import Flask
from flask_cors import CORS
from models import db
from user_service import user_bp
from category_service import category_bp
from expense_service import expense_bp

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:sayee123@localhost/my_user_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

app.register_blueprint(user_bp)
app.register_blueprint(category_bp)
app.register_blueprint(expense_bp)

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True, port=8089)

@app.route('/test-db')
def test_db():
    try:
        user_count = User.query.count()
        return jsonify({"message": f"Success! Connected to my_user_db. User count: {user_count}"})
    except Exception as e:
        return jsonify({"message": "Connection Failed", "error": str(e)})