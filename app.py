from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("mypage"))

@app.route("/mypage/me")
def my_page():
    return render_template("me.html")


@app.route("/mypage/contact", methods=["GET", "POST"])
def contact_page():
    if request.method == "POST":
        message = request.form.get("info")
        print("Nowa wiadomość z formularza:")
        print(message)
        return redirect(url_for("contact_page"))

    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)
