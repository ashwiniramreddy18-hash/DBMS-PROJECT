from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="Ashreddy@123",
    database="electrician_connect"
)

# Home Login Page
@app.route('/')
def home():
    return render_template("login.html")


# Login Validation
@app.route('/login', methods=['POST'])
def login():

    email = request.form['email']
    password = request.form['password']

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cur.fetchone()

    if user:
        return redirect('/dashboard')
    else:
        return "Invalid Email or Password"


# Register
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        password = request.form['password']

        cur = conn.cursor()

        cur.execute(
            "INSERT INTO users(name,email,phone,password) VALUES(%s,%s,%s,%s)",
            (name, email, phone, password)
        )

        conn.commit()

        return redirect('/')

    return render_template("register.html")


# Dashboard
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")


# Electricians
@app.route('/electricians')
def electricians():

    cur = conn.cursor()

    cur.execute("SELECT * FROM electricians")

    data = cur.fetchall()

    return render_template(
        "electricians.html",
        electricians=data
    )


# Book Service
@app.route('/book', methods=['GET', 'POST'])
def book():

    if request.method == 'POST':

        user_name = request.form['user_name']
        electrician_name = request.form['electrician_name']
        service_type = request.form['service_type']

        cur = conn.cursor()

        cur.execute(
            "INSERT INTO bookings(user_name,electrician_name,service_type,status) VALUES(%s,%s,%s,%s)",
            (user_name, electrician_name, service_type, "Pending")
        )

        conn.commit()

        return "Booking Successful!"

    return render_template("booking.html")


# Tool Rental
@app.route('/tools')
def tools():

    cur = conn.cursor()

    cur.execute("SELECT * FROM tools")

    data = cur.fetchall()

    return render_template(
        "tools.html",
        tools=data
    )


# Product Store
@app.route('/products')
def products():

    cur = conn.cursor()

    cur.execute("SELECT * FROM products")

    data = cur.fetchall()

    return render_template(
        "products.html",
        products=data
    )


# Tutorials
@app.route('/tutorials')
def tutorials():
    return render_template("tutorials.html")


# AI Assistant
@app.route('/assistant', methods=['GET', 'POST'])
def assistant():

    answer = ""

    if request.method == 'POST':

        question = request.form['question'].lower()

        if "switch" in question:
            answer = "Turn off power before installing a switch."

        elif "fan" in question:
            answer = "Ensure proper wiring and secure mounting."

        elif "safety" in question:
            answer = "Always switch off the main supply before work."

        elif "wiring" in question:
            answer = "Use proper gauge wires and insulated tools."

        else:
            answer = "Please consult a certified electrician."

    return render_template(
        "assistant.html",
        answer=answer
    )


if __name__ == "__main__":
    app.run(debug=True)