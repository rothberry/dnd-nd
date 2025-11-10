from ipdb import set_trace
from py_term_helpers import *
from flask import Flask
from flask_migrate import Migrate
from models import db


def create_app():
    app = Flask(__name__)
    mig = Migrate(app, db)
    db.init_app(app)
    return app

if __name__ == "__main__":
    port = 5555
    top_wrap(f"Server Running on {port}")
    app = create_app()
    app.run(port=port, debug=True)

