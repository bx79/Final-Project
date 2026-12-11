from flask import Blueprint, redirect, url_for, render_template, flash, request
from flask_login import current_user, login_required, login_user, logout_user
from ..forms import RegistrationForm, LoginForm
from .. import bcrypt
from ..models import User


users = Blueprint("users", __name__)

""" ************ User Management views ************ """

@users.route("/register", methods = ["GET", "POST"])
def register():
    if current_user.is_authenticated:
            return redirect(url_for('questions.home'))

    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(
            username = form.username.data,
            email = form.email.data,
            password = bcrypt.generate_password_hash(form.password.data).decode("utf-8"),
            quest_answered = 0,
            quest_right = 0
        )

        user.save()
        login_user(user)
        return redirect(url_for('users.account'))

    return render_template("register.html", form = form)


@users.route("/login", methods = ["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('questions.home'))
        
    form = LoginForm()
    if form.validate_on_submit():
        user = User.objects(username = form.username.data).first()
        if (user is not None) and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('users.account'))
        flash('authentication failed. try again')
    return render_template("login.html", form = form)

@users.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('questions.home'))

@users.route("/account", methods = ["GET", "POST"])
@login_required
def account():

    qs = current_user.quest_answered
    qr = current_user.quest_right
    if qr == 0:
        percent = 0
    else:
        percent = (qr/qs) * 100

    return render_template('account.html', username=current_user.username, qs=qs, percent=percent)