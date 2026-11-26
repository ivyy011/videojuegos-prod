
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo


class LoginForm(FlaskForm):
    username = StringField(
        'Usuario',
        validators=[DataRequired()]
    )

    password = PasswordField(
        'Contraseña',
        validators=[DataRequired()]
    )

    remember_me = BooleanField('Recordarme')

    submit = SubmitField('Ingresar')


class RegisterForm(FlaskForm):
    username = StringField(
        'Usuario',
        validators=[DataRequired(), Length(min=3, max=64)]
    )

    password = PasswordField(
        'Contraseña',
        validators=[DataRequired(), Length(min=8, max=128)]
    )

    confirm_password = PasswordField(
        'Confirmar contraseña',
        validators=[
            DataRequired(),
            EqualTo('password', message='Las contraseñas no coinciden')
        ]
    )

    submit = SubmitField('Registrarse')
