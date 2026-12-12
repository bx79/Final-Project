from ..forms import (
        PickTrivia, 
        PickRiddle, 
        PickCTrivia, 
        PickCRiddle, 
        AnswerQuestion, 
        WriteQuestion,
        Skip
    )
from flask import (
        redirect, 
        url_for, 
        render_template, 
        Blueprint, 
        flash,
        request,
        session,
        current_app
    )
from flask_login import current_user, login_required
from ..models import Question, User
import requests
import random

questions = Blueprint("questions", __name__)

# home page where players can start playing
@questions.route("/", methods = ["GET", "POST"])
def home():
    
    trivia = PickTrivia()
    riddle = PickRiddle()
    cTrivia = PickCTrivia()
    cRiddle = PickCRiddle()

    if trivia.validate_on_submit():
        return redirect(url_for('questions.sphynx', mode=True, custom=False))
    if riddle.validate_on_submit():
        return redirect(url_for('questions.sphynx', mode=False, custom=False))
    if cTrivia.validate_on_submit():
        return redirect(url_for('questions.sphynx', mode=True, custom=True))
    if cRiddle.validate_on_submit():
        return redirect(url_for('questions.sphynx', mode=False, custom=True))

    return render_template("home.html")



# page where players are asked a question, redirects to results
    # mode gives whether to ask a trivia (True) or riddle (False) question
@questions.route("/sphynx/<int:mode>/<int:custom>", methods = ["GET", "POST"])
def sphynx(mode, custom):

    if request.method == "GET":

        if custom:
            qs = list(Question.objects(qtype=bool(mode)))
            amt = len(qs)
            if amt == 0:
                flash("No custom questions yet.")
                return redirect(url_for("questions.home"))
            ran = random.randint(0, amt - 1)
            question = qs[ran]
            session["question"] = {
                "question" : question.question,
                "answer" : question.answer.strip().casefold(),
                "qtype" : bool(mode)
            }
        else:
            # get a question using the api
            base_url = ""
            if bool(mode):
                base_url = "https://api.api-ninjas.com/v1/trivia"
            else:
                base_url = "https://api.api-ninjas.com/v1/riddles"

            header = {"X-Api-Key": current_app.config["NINJA_API_KEY"]}

            response = requests.get(base_url, headers = header, timeout = 30)
                # array of json files: {"category", "question"}
            if response.status_code != 200:
                return redirect(url_for('custom_404'))

            q = response.json()

            session["question"] = {
                "question" : q[0]["question"],
                "answer" : q[0]["answer"].strip().casefold(),
                "qtype" : bool(mode)
            }

    # process and evaluate user's submission
    question = session.get("question")
    submission = AnswerQuestion()

    if submission.validate_on_submit():

        if current_user.is_authenticated:
            User.objects(username = current_user.username).update_one(inc__quest_answered=1)

        if submission.answer.data.casefold() == question["answer"]:

            session["solved"] = 1

            if current_user.is_authenticated:
                User.objects(username = current_user.username).update_one(inc__quest_right=1)

            return redirect(url_for('questions.results', question=question["question"], answer=question["answer"].upper(), correct=True))
        
        flash('wrong answer, try again')

    skip = Skip()
    if skip.validate_on_submit():
        session["solved"] = 0
        return redirect(url_for('questions.results', question=question["question"], answer=question["answer"].upper(), correct=False))

    return render_template("sphynx.html", form=submission, skip=skip, question=question)
        # pass in info for the question


# page where players see the results of their answer
@questions.route("/results", methods = ["GET"])
def results():
    solved = session.get("solved") == 1
        # 0 for True, able to solve; 1 for False, no solve
    if solved is None:
        return redirect(url_for("questions.home"))
    question = session.get("question")

    return render_template("results.html", question=question["question"], answer=question["answer"].upper(), correct=solved)

# page where users can write a custom question/trivia
@questions.route("/write", methods = ["GET", "POST"])
@login_required
def write_custom():

    customQuestion = WriteQuestion()

    qt = True

    if customQuestion.qtype.data != 't':
        qt = False

    if customQuestion.validate_on_submit():
        cq = Question(
            question = customQuestion.question.data,
            answer = customQuestion.answer.data,
            qtype = qt
        )
        cq.save()
        flash("Submitted!")
        return redirect(url_for('questions.home'))

    return render_template("write_question.html", form=customQuestion)

@login_manager.unauthorized_handler
def unauthorized():
    if request.path.startswith("/api/"):
        return jsonify({"error": "Authentication required"}), 401
    
    # Otherwise, redirect to login with the 'next' URL preserved
    return redirect(url_for("login", next=request.url))