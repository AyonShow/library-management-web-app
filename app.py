from flask import Flask, render_template, request, redirect, url_for
import mysql.connector as c

app = Flask(__name__)

# DATABASE CONNECTION (same as your old project)
con = c.connect(
    host="localhost",
    user="root",
    password="maitri1234",
    database="library_manager"
)

# ---------------- HOME PAGE ----------------
@app.route("/")
def index():
    return render_template("index.html")


# ---------------- ADD BOOK ----------------
@app.route("/addbook", methods=["GET", "POST"])
def addbook():
    if request.method == "POST":
        book_name = request.form["book_name"]
        book_code = request.form["book_code"]
        total = request.form["total"]
        subject = request.form["subject"]

        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO books VALUES (%s,%s,%s,%s)",
            (book_name, book_code, total, subject)
        )
        con.commit()

        return redirect(url_for("index"))

    return render_template("addbook.html")


# ---------------- ISSUE BOOK ----------------
@app.route("/issuebook", methods=["GET", "POST"])
def issuebook():
    if request.method == "POST":
        st_name = request.form["st_name"]
        st_id = request.form["st_id"]
        book_code = request.form["book_code"]
        issue_date = request.form["issue_date"]

        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO issue VALUES (%s,%s,%s,%s)",
            (st_name, st_id, book_code, issue_date)
        )

        cursor.execute(
            "UPDATE books SET total = total - 1 WHERE book_code = %s",
            (book_code,)
        )

        con.commit()
        return redirect(url_for("index"))

    return render_template("issuebook.html")


# ---------------- SUBMIT BOOK ----------------
@app.route("/submitbook", methods=["GET", "POST"])
def submitbook():
    if request.method == "POST":
        st_name = request.form["st_name"]
        st_id = request.form["st_id"]
        book_code = request.form["book_code"]
        submit_date = request.form["submit_date"]

        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO submit VALUES (%s,%s,%s,%s)",
            (st_name, st_id, book_code, submit_date)
        )

        cursor.execute(
            "UPDATE books SET total = total + 1 WHERE book_code = %s",
            (book_code,)
        )

        con.commit()
        return redirect(url_for("index"))

    return render_template("submitbook.html")


# ---------------- DISPLAY ALL BOOKS ----------------
@app.route("/books")
def books():
    cursor = con.cursor()
    cursor.execute("SELECT * FROM books")
    data = cursor.fetchall()
    return render_template("books.html", books=data)

# ---------------- SHOW ALL DELETED BOOKS ----------------

@app.route("/deletebook", methods=["GET", "POST"])
def deletebook():
    if request.method == "POST":
        code = request.form["book_code"]
        cursor = con.cursor()
        cursor.execute("DELETE FROM books WHERE book_code=%s", (code,))
        con.commit()
        return redirect(url_for("index"))
    return render_template("deletebook.html")


# ---------------- TABLE WHO ISSUED LIBRARY CARD ----------------

@app.route("/issuetable")
def issuetable():
    cursor = con.cursor()
    cursor.execute("SELECT * FROM issue")
    data = cursor.fetchall()
    return render_template("issuetable.html", issue=data)

# ---------------- SUBMIT TABLE ----------------

@app.route("/submittable")
def submittable():
    cursor = con.cursor()
    cursor.execute("SELECT * FROM submit")
    data = cursor.fetchall()
    return render_template("submittable.html", submit=data)


# ---------------- SEARCH BOOK BY SUBJECT----------------

@app.route("/searchbook", methods=["GET", "POST"])
def searchbook():
    books = []
    if request.method == "POST":
        subject = request.form["subject"]
        cursor = con.cursor()
        cursor.execute("SELECT * FROM books WHERE subject=%s", (subject,))
        books = cursor.fetchall()
    return render_template("searchbook.html", books=books)


# ---------------- ISSUE LIBRARY CARD ----------------

@app.route("/librarycard", methods=["GET", "POST"])
def librarycard():
    if request.method == "POST":
        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO library_card VALUES (%s,%s,%s,%s)",
            (
                request.form["name"],
                request.form["card"],
                request.form["reg"],
                request.form["stream"]
            )
        )
        con.commit()
        return redirect(url_for("index"))
    return render_template("librarycard.html")

# ---------------- SEARCH ISSUED BOOK BY REGISTRATION NUMBER  ----------------

@app.route("/searchissue", methods=["GET", "POST"])
def searchissue():
    data = []
    if request.method == "POST":
        reg = request.form["reg"]
        cursor = con.cursor()
        cursor.execute("SELECT * FROM issue WHERE registration_number=%s", (reg,))
        data = cursor.fetchall()
    return render_template("searchissue.html", data=data)


# ---------------- SEARCH SUBMITTED BOOK BY REGISTRATION NUMBER ----------------
@app.route("/searchsubmit", methods=["GET", "POST"])
def searchsubmit():
    data = []
    if request.method == "POST":
        reg = request.form["reg"]
        cursor = con.cursor()
        cursor.execute("SELECT * FROM submit WHERE registration_number=%s", (reg,))
        data = cursor.fetchall()
    return render_template("searchsubmit.html", data=data)


# ---------------- LIBRARY CARD HOLDERS TABLE ----------------

@app.route("/librarycards")
def librarycards():
    cursor = con.cursor()
    query = "SELECT * FROM library_card"
    cursor.execute(query)
    data = cursor.fetchall()
    return render_template("librarycards.html", cards=data)


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)
