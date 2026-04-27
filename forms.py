from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(message="Please enter your name."), Length(min=2, max=120)])
    email = StringField('Email', validators=[DataRequired(message="Please enter your email."), Email(message="Please enter a valid email address."), Length(max=200)])
    subject = StringField('Subject', validators=[Optional(), Length(max=200)])
    message = TextAreaField('Message', validators=[DataRequired(message="Please enter a message."), Length(min=10, message="Message must be at least 10 characters.")])
    submit = SubmitField('Send Message')
