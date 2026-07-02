from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect('notes.db')
    conn.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, content TEXT, time TEXT)')
    conn.close()

@app.route('/save', methods=['POST'])
def save_note():
    data = request.json
    note = data['content']
    time = datetime.now().strftime("%b %d, %I:%M %p")
    conn = sqlite3.connect('notes.db')
    conn.execute("INSERT INTO notes (content, time) VALUES (?, ?)", (note, time))
    conn.commit()
    conn.close()
    return jsonify({"msg": "saved"})

@app.route('/notes', methods=['GET'])
def get_notes():
    conn = sqlite3.connect('notes.db')
    notes = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify(notes)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)