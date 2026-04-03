from flask import Flask, request, render_template
import requests

app = Flask(__name__)

# suspicious words
keywords = ["login", "verify", "bank", "free", "win", "password"]

def expand_url(short_url):
    try:
        r = requests.get(short_url, allow_redirects=True)
        return r.url
    except:
        return None

def calculate_score(url):
    score = 0

    # HTTPS check
    if not url.startswith("https"):
        score += 2

    # keyword check
    for word in keywords:
        if word in url.lower():
            score += 2

    return score

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    expanded = ""
    status = ""

    if request.method == "POST":
        url = request.form["url"]
        expanded = expand_url(url)

        if not expanded:
            result = "Invalid URL"
            status = "unsafe"
        else:
            score = calculate_score(expanded)

            # classification
            if score >= 3:
                result = f"❌ Unsafe (Risk Score: {score})"
                status = "unsafe"
            else:
                result = f"✅ Safe (Risk Score: {score})"
                status = "safe"

    return render_template("index.html", result=result, expanded=expanded, status=status)

if __name__ == "__main__":
    app.run(debug=True)