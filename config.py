import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite://alunos.db'
    SQLALCHEMY_TRACK_MODFICATIONS = False
    SECRET_KEY = os.urandom(24)