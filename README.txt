My Chatbot Project - Full Setup (Purple Theme)
=============================================

Project files included:
- chatbot.py            -> Flask backend (defaults to DB user root / password tausif31)
- database.sql          -> Creates database 'my_chatbot', tables and sample FAQs
- templates/index.html  -> Frontend (signup + chat UI)
- static/styles.css     -> Purple theme styling
- static/script.js      -> Frontend JS for UI and API calls
- requirements.txt      -> Python dependencies

-------------------------
DOUBLE DETAILED SETUP GUIDE (step-by-step, with exact commands)
-------------------------

STEP A — Prepare environment (Windows)
1. Install Python (if not installed):
   - Go to https://www.python.org/downloads/
   - Download installer and run it. IMPORTANT: check "Add Python to PATH" during install.
2. Install MySQL Server & Workbench if not installed:
   - Download from https://dev.mysql.com/downloads/
   - Install and remember root password (default in this project is 'tausif31').

STEP B — Create project folder and extract files
1. Download and extract this ZIP to a folder, e.g.:
   C:\Users\YOURNAME\Downloads\my_chatbot_project
2. Open Command Prompt and navigate to the folder:
   cd "C:\Users\YOURNAME\Downloads\my_chatbot_project"

STEP C — Create database and tables
Option 1 (MySQL Workbench):
1. Open MySQL Workbench -> Connect to local instance as root.
2. Open the file 'database.sql' in Workbench (File -> Open SQL Script) and run it (click lightning bolt).
Option 2 (mysql CLI):
1. Open Command Prompt and run:
   mysql -u root -p
   (enter password when prompted)
2. In mysql> prompt run:
   SOURCE C:/Users/YOURNAME/Downloads/my_chatbot_project/database.sql;

STEP D — Install Python dependencies
1. (Optional but recommended) Create virtual environment:
   python -m venv venv
   venv\Scripts\activate
2. Install requirements:
   pip install -r requirements.txt

STEP E — Run the Flask app
1. In command prompt (inside project folder), run:
   python chatbot.py
2. You should see:
   * Running on http://127.0.0.1:5000
3. Open your browser and visit:
   http://127.0.0.1:5000

STEP F — Test
1. Enter your name & email on the page.
2. Click 'Start Chat' — type a question like 'what is bca' or 'fees' and press Send.
3. If the FAQ exists in database, bot will return answer; otherwise fallback rules apply.
4. To view stored chat history, query the chat_history table in MySQL:
   SELECT * FROM chat_history;

HOW TO CHANGE BACKGROUND IMAGE
1. Place your image file (e.g., GHRCEM.jpg) into the 'static' folder and rename to background.jpg
2. Reload the page (Ctrl+F5) — the background will update.

HOW TO CHANGE THE THEME COLOR (purple to other)
1. Open static/styles.css and at top change the --accent color in :root:
   :root{--accent:#8b5cf6; --accent-2:#7c3aed;}
2. Save and reload the page to see new color.

TROUBLESHOOTING COMMON ERRORS
- ModuleNotFoundError: mysql.connector
  -> Run: pip install mysql-connector-python
- Access denied for user 'root'@'localhost'
  -> Ensure MySQL server is running and the password is correct. Test with:
     mysql -u root -p
- Port already in use when starting Flask
  -> Stop any other server using port 5000 or change the port in chatbot.py (app.run(debug=True, port=5001))

If you want I can now:
- Include your actual background image (upload it here) and I'll embed it in the ZIP.
- Add more FAQ entries before you import the database.sql.
