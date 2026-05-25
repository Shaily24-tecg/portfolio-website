from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# ---------- DATABASE ----------
conn = sqlite3.connect('portfolio.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS contacts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    message TEXT
)
''')

conn.commit()
conn.close()

# ---------- HOME PAGE ----------
@app.route('/')
def home():
    return render_template('index.html')

# ---------- CONTACT FORM ----------
@app.route('/contact', methods=['POST'])
def contact():

    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO contacts(name, email, message)
    VALUES(?,?,?)
    ''', (name, email, message))

    conn.commit()
    conn.close()

    return "Message Sent Successfully!"

# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=True)