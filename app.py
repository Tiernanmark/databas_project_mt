import os

from flask import Flask

from models import db

app = Flask(__name__)

if app.debug:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///customers.db')
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

db.init_app(app)

with app.app_context():
    db.create_all()
    
@app.route('/')
def home():
    return 'Mortgage DB connected'