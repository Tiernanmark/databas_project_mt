import os

from flask import Flask, render_template, request, redirect, url_for

from models import db, Customer

app = Flask(__name__)

if app.debug:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///mortgages.db')
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

db.init_app(app)

with app.app_context():
    db.create_all()
    
@app.route('/')
def home():
    return 'Mortgage DB connected'

@app.route('/customers')
def customers():
    customers = Customer.query.all()
    return render_template('customers.html', customers=customers)

@app.route('/applications')
def applications():
    return render_template('applications.html')

@app.route('/documents')
def documents():
    return render_template('documents.html')