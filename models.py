from py_term_helpers import *
from ipdb import set_trace
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
Base = db.Model


class Character(Base):
    __tablename__ = 'characters'

    id = db.Column(db.Integer, primary_key=True)
    ab_str = db.Column(db.Integer, nullable=False)
    ab_dex = db.Column(db.Integer, nullable=False)
    ab_wis = db.Column(db.Integer, nullable=False)
    ab_int = db.Column(db.Integer, nullable=False)
    ab_chr = db.Column(db.Integer, nullable=False)

    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(
        db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
