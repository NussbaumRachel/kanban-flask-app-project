# app.py
from flask import Flask, render_template, request, redirect, jsonify
import json
import os

app = Flask(__name__)
DB_PATH = '/app/database/db.json'

def read_db():
    if not os.path.exists(DB_PATH):
        return []
    with open(DB_PATH, 'r') as f:
        return json.load(f)

def write_db(data):
    with open(DB_PATH, 'w') as f:
        json.dump(data, f)

@app.route('/')
def index():
    tasks = read_db()
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)