from flask import Flask, render_template, request, redirect
import sqlite3
import google.generativeai as genai

app = Flask(__name__)

# Gemini API
from google import genai

client = genai.Client(api_key="AIzaSyDAuJHexyNrFkMV7h5dLTVeW_SNZzxircM")

# Database create
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS leads(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
phone TEXT,
message TEXT
)
''')

conn.commit()
conn.close()

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Chatbot
# Chatbot
@app.route('/chat', methods=['POST'])
def chat():

    try:
        user_message = request.form['message']

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=user_message
        )

        return {
            "reply": response.text
        }

    except Exception as e:

        print("ERROR:", e)

        # Demo fallback responses
        if "ai" in user_message.lower():
            reply = "Artificial Intelligence (AI) is technology that enables machines to learn and make decisions like humans."

        elif "python" in user_message.lower():
            reply = "Python is a popular programming language used for AI, web development, and automation."

        elif "hello" in user_message.lower():
            reply = "Hello! Welcome to AI Business Assistant."

        else:
            reply = "AI service is temporarily unavailable. Please try again later."

        return {
            "reply": reply
        }

# Lead Form
@app.route('/submit', methods=['POST'])
def submit():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    message = request.form['message']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO leads(name,email,phone,message)
    VALUES(?,?,?,?)
    ''', (name,email,phone,message))

    conn.commit()
    conn.close()

    return redirect('/')

# Dashboard
@app.route('/dashboard')
def dashboard():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM leads")

    data = cursor.fetchall()

    conn.close()

    return render_template('dashboard.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)