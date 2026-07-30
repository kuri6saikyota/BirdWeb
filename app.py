from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# CSV読み込み
birds = pd.read_csv("birds.csv")


@app.route("/", methods=["GET", "POST"])
def home():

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
        "index.html",
        result=result
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)