import os

from flask import Flask, render_template, request, redirect, url_for

from models import db, Customer, Application, ApplicationCustomer

from datetime import date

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
    return render_template('index.html')

@app.route('/customers')
def customers():
    customers = Customer.query.all()
    return render_template('customers.html', customers=customers)

@app.route('/customers/add', methods=['POST'])
def add_customer():
    email = request.form['email'].strip()

    existing_customer = Customer.query.filter_by(email=email).first()

    if existing_customer:
        return "A customer with this email already exists."
    
    db.session.add(Customer(
        first_name=request.form['first_name'],
        last_name=request.form['last_name'],
        email=request.form['email'],
        phone=request.form['phone'],
        address=request.form['address'],
        
    ))
    
    db.session.commit()
    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
def customer_edit(customer_id):
    customer = db.get_or_404(Customer, customer_id)

    if request.method == 'GET':
        return render_template('customer_edit.html', customer=customer)

    customer.first_name = request.form['first_name']
    customer.last_name = request.form['last_name']
    customer.phone = request.form['phone']
    customer.email = request.form['email'].strip()
    customer.address = request.form['address']

    db.session.commit()
    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/delete', methods=['POST'])
def delete_customer(customer_id):
    customer = db.get_or_404(Customer, customer_id)
    db.session.delete(customer)
    db.session.commit()
    return redirect(url_for('customers'))
    
    

@app.route('/applications', methods=['GET', 'POST'])
def applications():
    
    if request.method=='POST':
        
        application = Application(
            property_value=request.form['property_value'],
            mortgage_amount=request.form['mortgage_amount'],
            deposit_amount=request.form['deposit_amount'],
            mortgage_term=request.form['mortgage_term'],
            application_status='Draft',
            application_date=date.today()
        )
        
        db.session.add(application)
        db.session.flush()
            
        applicant=ApplicationCustomer(
            customer_id=request.form['customer_id'],
            application_id=application.id,
            applicant_type='Primary'
        )
            
        db.session.add(applicant)
        db.session.commit()
            
        return redirect(url_for('applications'))
    
    return render_template(
        'applications.html',
        applications=Application.query.all(),
        customers=Customer.query.all()
    )


@app.route('/documents')
def documents():
    return render_template('documents.html')