from flask import Flask, render_template, request, session, redirect, url_for
import pandas as pd
import random


app = Flask(__name__)

# セッションを使うための鍵
app.secret_key = "birdquiz"


# CSV読み込み
birds = pd.read_csv("birds.csv")


# =========================
# ホーム
# =========================
@app.route("/")
def home():

    return render_template("home.html")



# =========================
# 検索機能
# =========================
@app.route("/search", methods=["GET", "POST"])
def search():

    result = None


    if request.method == "POST":

        name = request.form["bird"]

        # 和名で検索
        data = birds[birds["和名"] == name]


        if len(data) > 0:

            result = data.iloc[0].to_dict()


        else:

            result = "見つかりませんでした"



    return render_template(
        "search.html",
        result=result
    )



# =========================
# クイズメニュー
# =========================
@app.route("/quiz")
def quiz():

    return render_template("quiz_menu.html")



# =========================
# 英名クイズ開始
# =========================
@app.route("/quiz/english")
def english_quiz_start():


    # ランダムで10種選択
    questions = birds.sample(10).to_dict("records")


    # セッション保存
    session["questions"] = questions

    session["current"] = 0

    session["score"] = 0

    session["answers"] = []


    return redirect(
        url_for("english_quiz")
    )



# =========================
# 英名クイズ本体
# =========================
@app.route("/quiz/english/play", methods=["GET", "POST"])
def english_quiz():


    questions = session["questions"]

    current = session["current"]



    # 回答した場合
    if request.method == "POST":


        answer = request.form["answer"]


        correct = questions[current]["和名"]



        # 正解判定
        if answer == correct:

            session["score"] += 1

            result = "〇 正解"


        else:

            result = "× 不正解"



        # 回答履歴を保存

        session["answers"].append({

            "問題": questions[current]["英名"],

            "あなたの答え": answer,

            "正解": correct,

            "結果": result

        })


        session.modified = True



        return render_template(

            "quiz.html",

            question=questions[current],

            number=current + 1,

            result=result,

            correct_answer=correct,

            answered=True

        )




    # 次の問題へ進む

    if request.args.get("next"):


        session["current"] += 1

        current += 1




    # 10問終了

    if current >= 10:


        return render_template(

            "quiz_result.html",

            score=session["score"],

            answers=session["answers"]

        )




    # 問題表示

    return render_template(

        "quiz.html",

        question=questions[current],

        number=current + 1,

        answered=False

    )


# =========================
# 学名クイズ開始
# =========================
@app.route("/quiz/scientific")
def scientific_quiz_start():


    # ランダムで10種選択
    questions = birds.sample(10).to_dict("records")


    # セッション保存
    session["scientific_questions"] = questions

    session["scientific_current"] = 0

    session["scientific_score"] = 0

    session["scientific_answers"] = []


    return redirect(
        url_for("scientific_quiz")
    )



# =========================
# 学名クイズ本体
# =========================
@app.route("/quiz/scientific/play", methods=["GET", "POST"])
def scientific_quiz():


    questions = session["scientific_questions"]

    current = session["scientific_current"]



    # 回答した場合
    if request.method == "POST":


        answer = request.form["answer"]


        correct = questions[current]["和名"]



        # 正解判定
        if answer == correct:

            session["scientific_score"] += 1

            result = "〇 正解"


        else:

            result = "× 不正解"



        # 回答履歴を保存

        session["scientific_answers"].append({

            "問題": questions[current]["学名"],

            "あなたの答え": answer,

            "正解": correct,

            "結果": result

        })


        session.modified = True



        return render_template(

            "scientific_quiz.html",

            question=questions[current],

            number=current + 1,

            result=result,

            correct_answer=correct,

            answered=True

        )




    # 次の問題へ

    if request.args.get("next"):


        session["scientific_current"] += 1

        current += 1




    # 10問終了

    if current >= 10:


        return render_template(

            "scientific_result.html",

            score=session["scientific_score"],

            answers=session["scientific_answers"]

        )




    # 問題表示

    return render_template(

        "scientific_quiz.html",

        question=questions[current],

        number=current + 1,

        answered=False

    )

# =========================
# 起動
# =========================
if __name__ == "__main__":


    app.run(
        host="0.0.0.0",
        port=10000
    )