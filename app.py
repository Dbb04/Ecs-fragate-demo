from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_world():
    # A fun way to show the app is running!
    return '<h1>Hello, World! 🐳</h1><p>Your Python app is running on ECS Fargate!</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)