from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField('username', validators=[DataRequired()])
    password = PasswordField('Password')
    remember_me = BooleanField('Remember me')
    submit = SubmitField('Sign in')

class BookingForm(FlaskForm):
    numberOfDays = StringField('Number of Days', validators = [DataRequired()])
    submit = SubmitField('Confirm Booking')
