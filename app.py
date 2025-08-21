from flask import Flask
from flask_sqlalchemy import SQLAlchemy 
from config import Config 

app = Flask(__name__)
app.config.from_object(Config)

#criar instância do SQLAlquemy
db = SQLAlchemy(app)

from routes import alunos_routes

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)