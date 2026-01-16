from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'  
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    
    
    email_id = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    profile_picture_link = db.Column(db.String(2048))
    contact_number = db.Column(db.String(20))

class Category(db.Model):
    __tablename__ = 'category'
    categoryId = db.Column(db.Integer, primary_key=True)
    categoryName = db.Column(db.String(100))

class Expense(db.Model):
    __tablename__ = 'expense' 
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Numeric(10, 2))
    expense_date = db.Column(db.Date)
    description = db.Column(db.String(255))
    userId = db.Column(db.Integer, db.ForeignKey('users.id')) 
    categoryId = db.Column(db.Integer, db.ForeignKey('category.categoryId'))