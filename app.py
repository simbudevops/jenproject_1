from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="mysql",
    user="root",
    password="root123",
    database="dragondb"
)

cursor = db.cursor()

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/create_account', methods=['POST'])
def create_account():
    warrior_id = request.form['warrior_id']
    passcode = request.form['passcode']

    sql = "INSERT INTO users (warrior_id, passcode) VALUES (%s, %s)"
    values = (warrior_id, passcode)

    cursor.execute(sql, values)
    db.commit()

    return redirect('/')

@app.route('/login', methods=['POST'])
def login_user():
    warrior_id = request.form['warrior_id']
    passcode = request.form['passcode']

    sql = "SELECT * FROM users WHERE warrior_id=%s AND passcode=%s"
    values = (warrior_id, passcode)

    cursor.execute(sql, values)
    user = cursor.fetchone()

    if user:
        return render_template('dashboard.html')
    else:
        return "Invalid Credentials"

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    dragon_name = request.form['dragon_name']
    fire_power = request.form['fire_power']
    kingdom = request.form['kingdom']

    sql = """
    INSERT INTO dragon_details
    (dragon_name, fire_power, kingdom)
    VALUES (%s, %s, %s)
    """

    values = (dragon_name, fire_power, kingdom)

    cursor.execute(sql, values)
    db.commit()

    return "Dragon Details Saved Successfully"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
