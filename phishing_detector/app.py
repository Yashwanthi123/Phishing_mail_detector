from flask import Flask, render_template, request

app = Flask(__name__)

# ✅ Hardcoded demo results for video
demo_predictions = {
    "http://google.com": "✅ Safe Website",
    "http://github.com": "✅ Safe Website",
    "http://stackoverflow.com": "✅ Safe Website",
    "http://microsoft.com": "✅ Safe Website",
    "http://wikipedia.org": "✅ Safe Website",
    "http://secure-login-paypal.com": "❌ Phishing Website",
    "http://update-account-paypal-login.com": "❌ Phishing Website",
    "http://login-bank-verification.com": "❌ Phishing Website",
    "http://free-bitcoin-scam.com": "❌ Phishing Website",
    "http://cheap-android-apks.com": "❌ Phishing Website"
}

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    url_input = ""

    if request.method == "POST":
        url_input = request.form.get("url").lower()
        prediction = demo_predictions.get(
            url_input,
            "⚠️ URL not in demo. Cannot predict reliably."
        )

    return render_template("index.html", prediction=prediction, url=url_input)

if __name__ == "__main__":
    app.run(debug=True)
