
from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy.exc import IntegrityError

from extensions import db
from models import User
from . import auth_bp
from .forms import LoginForm, RegisterForm


# Ruta para registrar usuarios
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    if current_user.is_authenticated:
        return redirect(url_for('juegos'))

    form = RegisterForm()

    if form.validate_on_submit():

        username = form.username.data.strip()

        if len(username) < 3:
            flash('El usuario debe tener al menos 3 caracteres.', 'danger')
            return render_template('register.html', form=form)

        usuario_existente = User.query.filter_by(
            username=username
        ).first()

        if usuario_existente:
            flash('El usuario ya existe.', 'danger')
        else:
            nuevo_usuario = User(username=username)
            nuevo_usuario.password = form.password.data

            db.session.add(nuevo_usuario)

            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash('El usuario ya existe.', 'danger')
                return render_template('register.html', form=form)

            flash('Registro exitoso. Ahora puedes iniciar sesión.', 'success')

            return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)


# Ruta para iniciar sesión
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if current_user.is_authenticated:
        return redirect(url_for('juegos'))

    form = LoginForm()

    if form.validate_on_submit():

        username = form.username.data.strip()
        password = form.password.data

        user = User.query.filter_by(username=username).first()

        if user and user.verify_password(password):

            login_user(user, remember=form.remember_me.data)

            flash('Inicio de sesión exitoso.', 'success')

            return redirect(url_for('juegos'))

        else:
            flash('Usuario o contraseña incorrectos.', 'danger')

    return render_template('login.html', form=form)


# Ruta para cerrar sesión
@auth_bp.route('/logout', methods=['GET'])
@login_required
def logout():

    logout_user()

    flash('Has cerrado sesión correctamente.', 'success')

    return redirect(url_for('auth.login'))
