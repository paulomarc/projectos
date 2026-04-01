from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from extensions import db, login_manager

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua-chave-secreta-aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bookstore.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#db = SQLAlchemy(app)
#login_manager = LoginManager(app)

db.init_app(app)
login_manager.init_app(app)

login_manager.login_view = 'auth.login'
login_manager.login_message = 'Você precisa estar logado para acessar esta página. Entre com sua conta ou crie uma nova para continuar.'
login_manager.login_message_category = 'warning'

@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

# Registrar blueprints
from routes.main import main_bp
from routes.auth import auth_bp
from routes.admin import admin_bp

app.register_blueprint(main_bp)
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(admin_bp, url_prefix='/admin')

# Criar tabelas na base de dados
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5000)