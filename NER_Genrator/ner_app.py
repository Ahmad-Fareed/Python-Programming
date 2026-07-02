from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Hello World Made using flask"

app.run(debug=True)

