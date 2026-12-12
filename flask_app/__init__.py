from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_mongoengine import MongoEngine
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
db = MongoEngine()
login_manager = LoginManager()
bcrypt = Bcrypt()
from .users.routes import users
from .questions.routes import questions
import os

def custom_404(e):
    return render_template("404.html"), 404

@login_manager.unauthorized_handler
def unauthorized():
    if request.path.startswith("/api/"):
        return jsonify({"error": "Authentication required"}), 401
    
    # Otherwise, redirect to login with the 'next' URL preserved
    return redirect(url_for("login", next=request.url))

def create_app(test_config = None):
    app = Flask(__name__)

    app.config.from_pyfile("config.py", silent=False)
    if test_config is not None:
        app.config.update(test_config)

    app.config["NINJA_API_KEY"] = os.environ.get("NINJA_API_KEY")

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    app.register_blueprint(users)
    app.register_blueprint(questions)
    app.register_error_handler(404, custom_404)

    return app
