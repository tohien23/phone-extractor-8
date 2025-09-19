from flask import Flask, request, render_template
import re

app = Flask(__name__)

def extract_phones(text):
    # Regex bắt số điện thoại VN
    pattern = r"(?:\+84|0)(?:\d{9,10})"
    return re.findall(pattern, text)

@app.route("/", methods=["GET", "POST"])
def index():
    numbers = []
    if request.method == "POST":
        input_text = request.form.get("input_text", "")
        numbers = extract_phones(input_text)
    return render_template("index.html", numbers=numbers)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
