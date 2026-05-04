from flask import Flask, render_template, request, redirect, session, url_for
import csv
import os

app = Flask(__name__)
app.secret_key = "secret123"

FILE = "appointments.csv"

# Create CSV file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Email", "Mobile", "Role", "Date", "Time"])


# 🔹 HOME (LOGIN PAGE)
@app.route('/')
def home():
    return render_template("index.html")


# 🔹 LOGIN
@app.route('/login', methods=['POST'])
def login():
    session['name'] = request.form.get('name')
    session['email'] = request.form.get('email')
    session['mobile'] = request.form.get('mobile')
    return redirect('/appointment')


# 🔹 APPOINTMENT PAGE
@app.route('/appointment')
def appointment():
    return render_template("appointment.html")


# 🔹 BOOK APPOINTMENT
@app.route('/book', methods=['POST'])
def book():

    name = session.get('name')
    email = session.get('email')
    mobile = session.get('mobile')

    role = request.form.get("role")
    date = request.form.get("date")
    time = request.form.get("time")

    if not (name and email and mobile):
        return redirect('/')

    if role and date and time:
        with open(FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, email, mobile, role, date, time])

    return redirect("/dashboard")


# 🔹 DASHBOARD
@app.route('/dashboard')
def dashboard():

    data = []

    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)

            for row in reader:
                if len(row) == 6:
                    data.append(row)
    except:
        data = []

    total = len(data)

    manager = sum(1 for r in data if r[3] == "Manager")
    loan = sum(1 for r in data if r[3] == "Loan Officer")
    cashier = sum(1 for r in data if r[3] == "Cashier")

    return render_template(
        "dashboard.html",
        data=data,
        total=total,
        manager=manager,
        loan=loan,
        cashier=cashier
    )


# 🔹 CANCEL APPOINTMENT
@app.route('/cancel', methods=["GET", "POST"])
def cancel():

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

    if request.method == "POST":
        try:
            index = int(request.form.get("index"))

            # remove correct row (skip header)
            if 0 <= index < len(rows) - 1:
                rows.pop(index + 1)

            with open(FILE, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerows(rows)

        except:
            pass

        # ✅ FIXED REDIRECT (go to home/user page)
        return redirect(url_for('home'))

    data = rows[1:]
    return render_template("cancel.html", data=data)


# 🔹 VIEW PAGE
@app.route('/view')
def view():

    data = []

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            data.append(row)

    return render_template("view.html", data=data)


# 🔹 RUN
if __name__ == "__main__":
    app.run(debug=True)