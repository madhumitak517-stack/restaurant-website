from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect("restaurant.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    persons INTEGER
)
""")

conn.commit()
conn.close()

# Database code

# home page

@app.route("/")
def home():
    return render_template("index.html")

# menu page

@app.route("/menu")
def menu():
    return render_template("menu.html")

# booking page

@app.route("/booking", methods=["GET","POST"])
def booking():

    message = ""

    if request.method == "POST":

        name = request.form["name"]
        persons = request.form["persons"]

        conn = sqlite3.connect("restaurant.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO bookings(name, persons) VALUES (?, ?)",
            (name, persons)
        )

        conn.commit()
        conn.close()

        message = f"Thank You {name}! Your table for {persons} persons has been booked."

    return render_template("booking.html", message=message)

# contact

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/about")
def about():
    return render_template("about.html")

# admin page

@app.route("/admin")
def admin():

    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM bookings")
    data = cursor.fetchall()

    conn.close()

    return render_template("admin.html", data=data)

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

if __name__ == "__main__":
    app.run(debug=True)