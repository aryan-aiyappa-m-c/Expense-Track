from flask import Flask
from .models import db
from .views import main_bp
from .commands import init_db_cmd

def create_app():
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='sqlite:///{}'.format('expense_tracker.db'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    db.init_app(app)
    app.register_blueprint(main_bp)
    app.cli.add_command(init_db_cmd)
    return app
