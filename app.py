from flask import Flask, render_template, jsonify
import random
import string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate-password')
def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(12))
    return jsonify({'password': password})

if __name__ == '__main__':
    app.run(debug=True)