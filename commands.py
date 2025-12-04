import click
from flask import current_app
from .models import db, Category
from pathlib import Path
from datetime import datetime
import sqlite3
import os
import json
import click
from flask.cli import with_appcontext

@click.command('db-init')
@with_appcontext
def init_db_cmd():
    db.create_all()
    # seed default categories
    for name in ['Food','Transport','Entertainment','Others']:
        if not Category.query.filter_by(name=name).first():
            Category(name=name)
    # commit categories by creating and adding then committing
    c1 = Category(name='Food')
    c2 = Category(name='Transport')
    c3 = Category(name='Entertainment')
    c4 = Category(name='Others')
    db.session.add_all([c1,c2,c3,c4])
    db.session.commit()
    click.echo('Initialized the database and seeded categories')
