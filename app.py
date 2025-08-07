from flask import Flask, render_template, request
from dotenv import load_dotenv
from app.predictor import predict_user
import os

load_dotenv()  # Loads from .env

app = Flask(__name__)
BEARER_TOKEN = os.getenv("BEARER_TOKEN")

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        username = request.form['username']
        result = predict_user(username, BEARER_TOKEN)
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
