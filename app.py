import os

from datetime import date
from flask import Flask, render_template, request, redirect, url_for
from models import db, Customer, Application, ApplicationCustomer, Document

app = Flask(__name__)

if app.debug:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL',
        'sqlite:///mortgages.db'
    )
    
    app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
        "pool_pre_ping": True,
        "pool_recycle": 300,
        "pool_size": 2,
        "max_overflow": 0,
    }
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']
db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def home():
    applications = Application.query.all()

    return render_template(
        'index.html',
        applications=applications
    )

# CUSTOMER ROUTES
@app.route('/customers')
def customers():
    """Retrieves and displays all registered customers."""
    
    customers = Customer.query.all()

    return render_template(
        'customers.html',
        customers=customers
    )

@app.route('/customers/add', methods=['POST'])
def add_customer():
    """Creates a new customer after checking for an existing email address."""
    
    email = request.form['email'].strip()

    existing_customer = Customer.query.filter_by(email=email).first()

    if existing_customer:
        return "A customer with this email already exists."

    db.session.add(Customer(
        first_name=request.form['first_name'].strip(),
        last_name=request.form['last_name'].strip(),
        email=request.form['email'].strip(),
        phone=request.form['phone'].strip(),
        address=request.form['address'].strip()
    ))

    db.session.commit()

    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/edit', methods=['GET', 'POST'])
def customer_edit(customer_id):
    """Displays the customer edit form and updates the customer record."""
    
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
        return render_template(
            'customer_edit.html',
            customer=customer
        )

    customer.first_name = request.form['first_name'].strip()
    customer.last_name = request.form['last_name'].strip()
    customer.phone = request.form['phone'].strip()
    customer.email = request.form['email'].strip()
    customer.address = request.form['address'].strip()

    db.session.commit()

    return redirect(url_for('customers'))

@app.route('/customers/<int:customer_id>/delete', methods=['POST'])
def delete_customer(customer_id):
    """Deletes the selected customer and their associated records."""
    
    customer = db.get_or_404(Customer, customer_id)

    db.session.delete(customer)
    db.session.commit()

    return redirect(url_for('customers'))

# APPLICATION ROUTES
@app.route('/applications', methods=['GET', 'POST'])
def applications():
    """Displays mortgage applications and handles the creation of new applications."""
    
    if request.method == 'POST':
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

        applicant = ApplicationCustomer(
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
    """Retrieves and displays an individual mortgage application and its documents."""
    
    application = db.get_or_404(Application, id)

    return render_template(
        'application_detail.html',
        application=application,
        documents=Document.query.filter_by(application_id=id).all()
    )

@app.route('/applications/<int:id>/edit', methods=['GET', 'POST'])
def edit_application(id):
    """Displays the application edit form and updates an existing application."""
    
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
    """Deletes the selected mortgage application and its associated records."""
    
    application = db.get_or_404(Application, id)

    db.session.delete(application)
    db.session.commit()

    return redirect(url_for('applications'))


# DOCUMENT ROUTES
@app.route('/documents', methods=['GET', 'POST'])
def documents():
    """Displays existing documents and handles the addition of new documents."""
    
    if request.method == 'POST':
        document = Document(
            application_id=request.form['application_id'],
            document_name=request.form['document_name'].strip(),
            document_type=request.form['document_type'],
            document_status=request.form['document_status'],
            date_received=(
                date.today()
                if request.form['document_status'] == 'Received'
                else None
            )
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
    """Displays the document edit form and updates an existing document."""
    
    document = db.get_or_404(Document, id)

    if request.method == 'POST':
        document.document_name = request.form['document_name'].strip()
        document.document_type = request.form['document_type']
        document.document_status = request.form['document_status']
        document.date_received = (
            date.today()
            if document.document_status == 'Received'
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
    """Deletes the selected document from the database."""
    
    document = db.get_or_404(Document, id)

    db.session.delete(document)
    db.session.commit()

    return redirect(url_for('documents'))
