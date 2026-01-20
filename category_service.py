from flask import Blueprint, request, jsonify
from models import db, Category

category_bp = Blueprint('category_bp', __name__)

@category_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = Category.query.all()
    
    return jsonify([{"id": c.categoryId, "name": c.categoryName} for c in categories])

@category_bp.route('/categories', methods=['POST'])
def add_category():
    data = request.json
    new_cat = Category(categoryName=data['categoryName'])
    db.session.add(new_cat)
    db.session.commit()
    return jsonify({"message": "Category added"}), 201