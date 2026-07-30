from flask import Flask, request, jsonify
from db import Base, engine, SessionLocal
import model
import PyPDF2
import docx
import json


app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the AI Career Copilot!"

if __name__ == "__main__":
    app.run(debug=True) 