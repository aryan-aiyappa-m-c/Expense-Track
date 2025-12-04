import os
from app import create_app
from app.models import db, Category, Expense
import tempfile

def test_app_and_db():
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True
    with app.app_context():
        db.init_app(app)
        db.create_all()
        c = Category(name='TestCat')
        db.session.add(c)
        db.session.commit()
        e = Expense(amount=10, category_id=c.id)
        db.session.add(e)
        db.session.commit()
        assert Expense.query.count() == 1
