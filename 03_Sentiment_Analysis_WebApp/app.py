from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
  result = None
  user_text = ""

  if request.method == "POST":
    user_text = request.form.get("text", "").strip()
    if user_text:
      blob = TextBlob(user_text)
      polarity = round(blob.sentiment.polarity, 3)  # -1.0 to +1.0
      subjectivity = round(blob.sentiment.subjectivity, 3)  # 0.0 to 1.0

      if polarity > 0.05:
        sentiment = "Positive"
        color = "#16a34a"
      elif polarity < -0.05:
        sentiment = "Negative"
        color = "#dc2626"
      else:
        sentiment = "Neutral"
        color = "#64748b"

      result = {
          "sentiment": sentiment,
          "polarity": polarity,
          "subjectivity": subjectivity,
          "color": color,
      }

  return render_template("index.html", result=result, user_text=user_text)


if __name__ == "__main__":
  app.run(debug=True)