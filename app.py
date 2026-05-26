from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Docker CI/CD Pipeline! This is my practice page for learning Docker and CI/CD concepts."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)