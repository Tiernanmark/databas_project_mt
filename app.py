import os

from flask import Flask, render_template, request, redirect, url_for

from models import db, Customer, Application, ApplicationCustomer, Document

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
    applications = Application.query.all()
    return render_template('index.html', applications=applications)

# CUSTOMERS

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
        first_name=request.form['first_name'].strip(),
        last_name=request.form['last_name'].strip(),
        email=request.form['email'].strip(),
        phone=request.form['phone'].strip(),
        address=request.form['address'].strip(),
        
    ))
    
    db.session.commit()
    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
def customer_edit(customer_id):
    customer = db.get_or_404(Customer, customer_id)
    
    if request.method == 'POST':
        email = request.form['email'].strip()
        existing_customer = Customer.query.filter(
            Customer.email == email,
            Customer.id != customer_id
        ).first()
        if existing_customer:
            return "A customer with this email already exists."

    if request.method == 'GET':
        return render_template('customer_edit.html', customer=customer)

    customer.first_name = request.form['first_name'].strip()
    customer.last_name = request.form['last_name'].strip()
    customer.phone = request.form['phone'].strip()
    customer.email = request.form['email'].strip()
    customer.address = request.form['address'].strip()

    db.session.commit()
    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/delete', methods=['POST'])
def delete_customer(customer_id):
    customer = db.get_or_404(Customer, customer_id)
    db.session.delete(customer)
    db.session.commit()
    return redirect(url_for('customers'))
    
# APPLICATIONS   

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

@app.route('/applications/<int:id>')
def view_application(id):
    
    application = db.get_or_404(Application, id)

    return render_template(
        'application_detail.html',
        application=application,
        documents=Document.query.filter_by(application_id=id).all()
    )

@app.route('/applications/<int:id>/edit', methods=['GET', 'POST'])
def edit_application(id):

    application = db.get_or_404(Application, id)

    if request.method == 'POST':

        application.property_value = request.form['property_value']
        application.mortgage_amount = request.form['mortgage_amount']
        application.deposit_amount = request.form['deposit_amount']
        application.mortgage_term = request.form['mortgage_term']

        db.session.commit()

        return redirect(url_for('view_application', id=id))

    return render_template(
        'edit_application.html',
        application=application
    )
    
@app.route('/applications/<int:id>/delete', methods=['POST'])
def delete_application(id):
    application = db.get_or_404(Application, id)
    db.session.delete(application)
    db.session.commit()
    return redirect(url_for('applications'))
        

# DOCUMENTS

@app.route('/documents', methods=['GET', 'POST'])
def documents():
    if request.method == 'POST':
    
        document = Document(
            application_id=request.form['application_id'],
            document_name=request.form['document_name'].strip(),
            document_type=request.form['document_type'],
            document_status=request.form['document_status'],
            date_received=(
                date.today()
                if request.form['document_status']=='Received'
                else None)  
        )
    
        db.session.add(document)
        db.session.commit()
        return redirect(url_for('documents'))
    
    return render_template(
            'documents.html', 
            documents=Document.query.all(), 
            applications=Application.query.all()
            )
    
@app.route('/documents/<int:id>/edit', methods=['GET', 'POST'])
def edit_document(id):

    document = db.get_or_404(Document, id)

    if request.method == 'POST':

        document.document_name = request.form['document_name'].strip()
        document.document_type = request.form['document_type']
        document.document_status = request.form['document_status']
        document.date_received=(
            date.today()
            if document.document_status=='Received'
            else None
        )

        db.session.commit()

        return redirect(url_for('documents'))

    return render_template(
        'edit_document.html',
        document=document
    )

@app.route('/documents/<int:id>/delete', methods=['POST'])
def delete_document(id):
    document = db.get_or_404(Document, id)
    db.session.delete(document)
    db.session.commit()
    return redirect(url_for('documents'))