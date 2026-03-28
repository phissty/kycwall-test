from flask import Flask, render_template, request, redirect, session
from database import SessionLocal, engine
from models import Base, User, Wallet
from mock_sumsub import sumsub
import random
import string

Base.metadata.create_all(engine)

app = Flask(__name__)
app.secret_key = "supersecret"

db = SessionLocal()


def generate_wallet():

    return "0x" + "".join(
        random.choice(string.hexdigits)
        for _ in range(32)
    )


@app.route("/")
def home():

    if "user_id" not in session:
        return redirect("/login")

    user = db.query(User).filter(
        User.id == session["user_id"]
    ).first()

    wallets = db.query(Wallet).filter(
        Wallet.user_id == user.id
    ).all()

    return render_template(
        "dashboard.html",
        user=user,
        wallets=wallets
    )


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User(
            email=email,
            password=password
        )

        db.add(user)
        db.commit()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = db.query(User).filter(
            User.email == email
        ).first()

        if user and user.password == password:

            session["user_id"] = user.id
            return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()
    return redirect("/login")


@app.route("/verify")
def verify():

    user = db.query(User).filter(
        User.id == session["user_id"]
    ).first()

    result = sumsub.start_verification(user.id)

    user.kyc_status = result["kyc_result"]

    db.commit()

    return redirect("/")


@app.route("/create_wallet")
def create_wallet():

    user_id = session["user_id"]

    wallet = Wallet(
        user_id=user_id,
        address=generate_wallet()
    )

    db.add(wallet)
    db.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)