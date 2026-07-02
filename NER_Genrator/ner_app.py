from flask import Flask,render_template,request
from db import DataBase

dbo = DataBase()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')



@app.route('/register')
def register():
    return render_template('register.html') 

@app.route('/registration',methods=['POST'])
def registration():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    result = dbo.insert(username,email,password)
    return result

app.run(debug=True)