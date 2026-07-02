from flask import Flask, render_template, request, redirect, session, url_for
from db import DataBase
import api 

dbo = DataBase()

app = Flask(__name__)
app.secret_key = 'ner-generator-secret-key'


def login_required(view_function):
    def wrapped_view(*args, **kwargs):
        if 'email' not in session:
            return redirect(url_for('index'))
        return view_function(*args, **kwargs)

    wrapped_view.__name__ = view_function.__name__
    return wrapped_view

@app.route('/')
def index():
    if 'email' in session:
        return redirect(url_for('profile'))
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
        session['email'] = email
        return redirect('/profile')
    else:
        return render_template('login.html',message='Invalid Email or Password')

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html', email=session.get('email'))

@app.route('/ner')
@login_required
def ner():
    return render_template('ner.html')

@app.route('/perform_ner',methods=['POST'])
@login_required
def perform_ner():
    text = request.form.get('text', '')
    result = api.perform_ner(text)
    return render_template('ner.html', text=text, result=result)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)