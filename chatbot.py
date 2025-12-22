from flask import Flask, render_template, request, jsonify
import mysql.connector, os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST','localhost'),
        user=os.getenv('DB_USER','root'),
        password=os.getenv('DB_PASS','tausif31'),
        database=os.getenv('DB_NAME','my_chatbot')
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def get_response():
    user_message = request.form.get('msg','').strip().lower()
    email = request.form.get('email','').strip() or 'anonymous@example.com'
    answer = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT answer FROM faqs WHERE question LIKE %s LIMIT 1", (f"%{user_message}%",))
        row = cursor.fetchone()
        if row:
            answer = row['answer']
        cursor.close()
        conn.close()
    except Exception as e:
        print("DB error:", e)

    # Smart Keyword Matching
    if not answer:
        if "admission" in user_message:
            answer = "Admissions are open! Apply online or visit our campus in Jalgaon."
        elif "fee" in user_message:
            answer = "Fees vary by course. BCA ₹45,000/year and B.Tech ₹80,000/year."
        elif "placement" in user_message:
            answer = "Top companies like Infosys, TCS, and Wipro visit our campus every year."
        elif "address" in user_message or "jalgaon" in user_message:
            answer = "Our college is located in Jalgaon, Maharashtra."
        elif "course" in user_message:
            answer = "We offer BCA, BBA, B.Tech, MCA, and M.Tech programs."
        else:
            answer = "Sorry, I couldn’t find that. Please contact info@ghrcemjalgaon.edu.in."

    # Save Chat History
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO chat_history (user_email, message, response) VALUES (%s,%s,%s)", (email, user_message, answer))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        print("Could not save chat:", e)

    return jsonify({'response': answer})

if __name__ == '__main__':
    app.run(debug=True)
