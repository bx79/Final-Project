from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, SelectField
from wtforms.validators import (
    InputRequired,
    Length,
    Email,
    EqualTo,
    ValidationError,
)
from .models import User

class RegistrationForm(FlaskForm):
    username = StringField(
        "Username", validators=[InputRequired(), Length(min=1, max=40)]
    )
    email = StringField("Email", validators=[InputRequired(), Email()])
    password = PasswordField("Password", validators=[InputRequired()])
    confirm_password = PasswordField(
        "Confirm Password", validators=[InputRequired(), EqualTo("password")]
    )
    submit = SubmitField("Sign Up")

    def validate_username(self, username):
        user = User.objects(username=username.data).first()
        if user is not None:
            raise ValidationError("Username is taken")

    def validate_email(self, email):
        user = User.objects(email=email.data).first()
        if user is not None:
            raise ValidationError("Email is taken")

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[InputRequired()])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Submit')

class PickTrivia(FlaskForm):
    submit = SubmitField('Answer a Trivia Question')

class PickRiddle(FlaskForm):
    submit = SubmitField('Answer a Riddle Question')

class PickCTrivia(FlaskForm):
    submit = SubmitField('Answer a Community Written Trivia Question')

class PickCRiddle(FlaskForm):
    submit = SubmitField('Answer a Community Written Riddle Question')

class WriteQuestion(FlaskForm):
    qtype = SelectField('Trivia or Riddle?', choices=[('t', 'Trivia'), ('r', 'Riddle')])
    question = StringField('Custom Question', validators=[InputRequired(), Length(min=1, max=75)])
    answer = StringField('The Answer', validators=[InputRequired(), Length(min=1, max=30)])
    submit = SubmitField('Submit')

#class WriteRiddle(FlaskForm):
#    riddle = StringField('Custom Riddle', validators=[InputRequired(), Length(min=1, max=75)])
#    answer = StringField('The Answer', validators=[InputRequired(), Length(min=1, max=30)])
#    submit = SubmitField('Submit')

class AnswerQuestion(FlaskForm):
    answer = StringField('Your Answer', validators=[InputRequired(), Length(min=1, max=30)])
    submit = SubmitField('Submit')

#class AnswerRiddle(FlaskForm):
#    answer = StringField('Your Answer', validators=[InputRequired()])
#    submit = SubmitField('Submit')

class Skip(FlaskForm):
    skip = SubmitField('Give Up')