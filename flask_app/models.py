from flask_login import UserMixin
from . import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.objects(id = user_id).first()

class User(db.Document, UserMixin):
    username = db.StringField(required=True, min_length=1, max_length=40)
    email = db.StringField(required=True)
    password = db.StringField(required=True)
    quest_answered = db.IntField(required=True, min_value=0, default=0)
    quest_right = db.IntField(required=True, min_value=0, default=0)

    def get_id(self):
        return str(self.id)

class Question(db.Document):
    question = db.StringField(required=True, min_length=1, max_length=100)
    answer = db.StringField(required=True, min_length=1, max_length=50)
    qtype = db.BooleanField()
        #qtype gives whether the question is trivia (true) or riddle (false)

    def get_id(self):
        return str(self.id)