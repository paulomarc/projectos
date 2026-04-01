from flask import Blueprint, render_template, request, redirect,url_for, flash
from flask_login import login_user, logout_user, login_required
from extensions import db
from models import User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')
        lembrar = request.form.get('lembrar',False)

        user = User.query.filter_by(email=email).first()

        if user and user.check_senha(senha):
            login_user(user, remember = lembrar)
            next_page = request.args.get('next')
            flash('Login realizado com sucesso!')
            return redirect(next_page or url_for('main.home'))
        else:
            flash('Email ou senha incorretos.','danger')

    return render_template('login.html')

@auth_bp.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        confirmar_senha = request.form.get('confirmar_senha')

        if senha != confirmar_senha:
            flash('As senhas nao correspondem','danger')
            return render_template('register.html')

        user_existente = User.query.filter_by(email=email).first()
        if user_existente:
            flash('Este email ja esta cadastrado','warning')
            return render_template('register.html')
        novo_user = User(nome=nome, email=email)
        novo_user.set_senha(senha)

        db.session.add(novo_user)
        db.session.commit()

        flash('Conta criada com sucecsso','success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logout realoizado com sucesso.','info')
    return redirect(url_for('main.home'))