
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import UniqueConstraint


db = SQLAlchemy()


class Customer(db.Model):
    __tablename__ = 'customers'

    id = db.mapped_column(db.Integer, primary_key=True)
    first_name = db.mapped_column(db.String(100), nullable=False)
    last_name = db.mapped_column(db.String(100), nullable=False)
    email = db.mapped_column(
        db.String(200),
        nullable=False,
        unique=True
    )
    phone = db.mapped_column(db.String(30), nullable=False)
    address = db.mapped_column(db.String(300), nullable=False)

    applications = db.relationship(
        'ApplicationCustomer',
        back_populates='customer',
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return f'<Customer {self.first_name} {self.last_name}>'


class Application(db.Model):
    __tablename__ = 'applications'

    id = db.mapped_column(db.Integer, primary_key=True)
    property_value = db.mapped_column(db.Numeric(12, 2), nullable=False)
    mortgage_amount = db.mapped_column(db.Numeric(12, 2), nullable=False)
    deposit_amount = db.mapped_column(db.Numeric(12, 2), nullable=False)
    mortgage_term = db.mapped_column(db.Integer, nullable=False)
    application_status = db.mapped_column(db.String(100), nullable=False)
    application_date = db.mapped_column(db.Date, nullable=False)

    applicants = db.relationship(
        'ApplicationCustomer',
        back_populates='application',
        cascade='all, delete-orphan'
    )

    documents = db.relationship(
        'Document',
        back_populates='application',
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return f'<Application {self.id}>'


class ApplicationCustomer(db.Model):
    __tablename__ = 'application_customers'

    __table_args__ = (
        UniqueConstraint('customer_id', 'application_id'),
    )

    id = db.mapped_column(db.Integer, primary_key=True)

    customer_id = db.mapped_column(
        db.Integer,
        db.ForeignKey('customers.id'),
        nullable=False
    )

    application_id = db.mapped_column(
        db.Integer,
        db.ForeignKey('applications.id'),
        nullable=False
    )

    applicant_type = db.mapped_column(db.String(100), nullable=False)

    customer = db.relationship(
        'Customer',
        back_populates='applications'
    )

    application = db.relationship(
        'Application',
        back_populates='applicants'
    )

    def __repr__(self):
        return f'<ApplicationCustomer {self.id}>'


class Document(db.Model):
    __tablename__ = 'documents'

    id = db.mapped_column(db.Integer, primary_key=True)

    application_id = db.mapped_column(
        db.Integer,
        db.ForeignKey('applications.id'),
        nullable=False
    )

    document_name = db.mapped_column(db.String(200), nullable=False)
    document_type = db.mapped_column(db.String(200), nullable=False)
    document_status = db.mapped_column(db.String(100), nullable=False)
    date_received = db.mapped_column(db.Date, nullable=True)

    application = db.relationship(
        'Application',
        back_populates='documents'
    )

    def __repr__(self):
        return f'<Document {self.id}>'
