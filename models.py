from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Customer(db.Model):
    __tablename__ = 'customers'
    id = db.mapped_column(db.Integer, primary_key=True)
    first_name = db.mapped_column(db.String(100), nullable=False)
    last_name = db.mapped_column(db.String(100), nullable=False)
    email= db.mapped_column(db.String(200), nullable=False)
    phone = db.mapped_column(db.String(30), nullable=False)
    address = db.mapped_column(db.String(300), nullable=False)
    
    def __repr__(self):
        return f'<Customer {self.first_name} {self.last_name}>'
    
    