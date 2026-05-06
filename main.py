from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///session.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

def safe_commit():
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print("DB Error:", e)

with app.app_context():
    db.create_all()

    u = User(name="Ali")
    db.session.add(u)
    safe_commit()
