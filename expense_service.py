from flask import Blueprint, request, jsonify
from models import db, Expense
from sqlalchemy import extract
from datetime import datetime

expense_bp = Blueprint('expense_bp', __name__)

@expense_bp.route('/expenses', methods=['POST'])
def add_expense():
    data = request.json
    new_exp = Expense(
        amount=data['amount'],
        expense_date=datetime.strptime(data['date'], '%Y-%m-%d'),
        description=data.get('description'),
        userId=data['userId'],
        categoryId=data['categoryId']
    )
    db.session.add(new_exp)
    db.session.commit()
    return jsonify({"message": "Expense added"}), 201

@expense_bp.route('/expenses/view', methods=['GET'])
def view_expenses():
    user_id = request.args.get('userId')
    year = request.args.get('year')
    month = request.args.get('month')
    
    query = Expense.query.filter_by(userId=user_id)
    #SELECT * FROM expense WHERE userId = 1
    if year:
        query = query.filter(extract('year', Expense.expense_date) == year)
    if month:
        query = query.filter(extract('month', Expense.expense_date) == month)
    
    results = query.all()
    #(Final Execution): SELECT id, amount, expense_date, description, userId, categoryId 
    # FROM expense WHERE userId = 1 AND YEAR(expense_date) = 2023 AND MONTH(expense_date) = 10;
    return jsonify([{"id": e.id, "amount": float(e.amount), "date": str(e.expense_date)} for e in results])