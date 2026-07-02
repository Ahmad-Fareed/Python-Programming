from flask import Flask,render_template,request,redirect
from db import DataBase
import api 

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
    if result == 1:
        return render_template('login.html',message='Registeratiion Successful,Please Login')
    else:
        return render_template('register.html',message='Email Already Exists,Please Try Again')

@app.route('/perform_login',methods=['POST'])
def perform_login():
    email = request.form['email']
    password = request.form['password']
    result = dbo.get_user(email,password)
    if result == 1:
        return redirect('/profile')
    else:
        return render_template('login.html',message='Invalid Email or Password')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/ner')
def ner():
    return render_template('ner.html')

@app.route('/perform_ner',methods=['POST'])
def perform_ner():
    text = request.form['text']
    result = api.perform_ner(text)
    # Process the NER logic here
    print(result)
    return "Something"  # Placeholder, replace with actual NER results

app.run(debug=True)