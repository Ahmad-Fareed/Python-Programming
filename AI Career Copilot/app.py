from flask import Flask, request, jsonify, session, redirect
from db import Base, engine, SessionLocal, render_template
import model
import PyPDF2
import docx
import json


app = Flask(__name__)
app.secret_key = "your_secret_key"  # Replace with a secure secret key in production
Base.metadata.create_all(bind=engine)

@app.route("/")
def home():
    if "user" in session:
        return redirect("/dashboard")   
    return redirect("/login")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = SessionLocal()
        existing_user = db.query(model.User).filter_by(email=email).first()
        if existing_user:
            return "User already exists. Please log in."

        new_user = model.User(email=email, password=password)
        db.add(new_user)
        db.commit()
        db.close()

        session["user"] = email
        return redirect("/login")

    return render_template("signup.html")

    
    
if __name__ == "__main__":
    app.run(debug=True) 