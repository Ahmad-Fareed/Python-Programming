from flask import Flask, request, jsonify, session, redirect
from db import Base, engine, SessionLocal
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
    
if __name__ == "__main__":
    app.run(debug=True) 