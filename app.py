from flask import Flask, render_template, request, redirect, flash, session
import sqlite3
import os
from datetime import datetime
from ai_engine import analyze_10th_marks
from ai_engine_12th import analyze_cse, analyze_bio, analyze_commerce, analyze_bm

app = Flask(__name__)
COLLEGE_LINKS = {
    "Anna University CEG": "/college/anna",
    "Rajalakshmi Engineering College": "/college/rec",
    "Saveetha Dental College": "/college/saveetha",
    "Saveetha Engineering College": "/college/saveetha",
    "MIT Campus": "/college/mit",
    "SRM IST": "/college/srm",
    "SRM University": "/college/srm",
    "Loyola College": "/college/loyola",
    "Madras Christian College": "/college/mcc",
    "Stanley Medical College": "/college/stanley",
    "Hindustan Institute of Technology and Science": "/college/hindustan",
    "Dr. M.G.R. Educational and Research Institute": "/college/mgr",
    "Guru Nanak College": "/college/guru",
    "Sathyabama Institute of Science and Technology": "/college/sathyabama",
    "Panimalar Engineering College": "/college/panimalar",
    "VIT Chennai": "/college/vit",
    "VIT": "/college/vit",
    "SSN College of Engineering": "/college/ssn"
}
COLLEGE_LINKS.update({

    "Vinayaka Mission Homeopathy College": "/college/vinayaka",

    "Apollo College of Nursing": "/college/apollo",

    "Sri Ramachandra University": "/college/sriramachandra",

    "Meenakshi Academy of Higher Education": "/college/meenakshi",

    "JSS College of Pharmacy": "/college/jss"

})
app.secret_key = "pathwise123"

UPLOAD_FOLDER = "uploads/marksheets"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        level = request.form.get("level")

        if not level:
            return render_template(
                "login.html",
                error="Please select your completed course"
            )

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT completed_course
            FROM users
            WHERE email=? AND password=?
        """, (email, password))

        user = cursor.fetchone()
        conn.close()

        print("Selected Level =", level)
        print("Entered Email =", email)
        print("Entered Password =", password)
        print("User Found =", user)

        if user:
            course = user[0]

            if course != level:
                return render_template(
                    "login.html",
                    error="Selected Course Does Not Match"
                )

            session["email"] = email
            flash(f"Welcome {email} to PATHWISE! Login Successful.", "success")

            if course == "10th":
                return redirect("/dashboard10")
            elif course == "12th":
                return redirect("/dashboard12")
            elif course == "UG":
                return redirect("/dashboardUG")
            elif course == "PG":
                return redirect("/dashboardPG")

        return render_template(
            "login.html",
            error="Invalid Email or Password"
        )

    success = request.args.get("success")
    return render_template("login.html", success=success)


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        firstname = request.form["firstname"]
        lastname = request.form["lastname"]
        age = request.form["age"]
        dob = request.form["dob"]
        phone = request.form["phone"]
        country = request.form["country"]
        completed_course = request.form["completed_course"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users
            (firstname, lastname, age, dob, phone, country,
             completed_course, email, password)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            firstname,
            lastname,
            age,
            dob,
            phone,
            country,
            completed_course,
            email,
            password
        ))

        conn.commit()
        conn.close()

        return redirect("/login?success=1")

    return render_template("signup.html")


@app.route("/dashboard10")
def dashboard10():
    return render_template("dashboard10.html")


@app.route("/dashboard12")
def dashboard12():
    return render_template("dashboard12.html")


@app.route("/12thCSE")
def cse_page():
    return render_template("12thCSE.html")


@app.route("/12THBIO")
def bio_page():
    return render_template("12THBIO.html")


@app.route("/12thcomm")
def comm_page():
    return render_template("12thcomm.html")


@app.route("/12thBM")
def bm_page():
    return render_template("12thBM.html")


@app.route("/dashboardUG")
def dashboardUG():
    return render_template("dashboardUG.html")


@app.route("/dashboardPG")
def dashboardPG():
    return render_template("dashboardPG.html")

#10th
@app.route("/submit_marksheet", methods=["POST"])
def submit_marksheet():
    email = session.get("email")

    full_name = request.form["full_name"]
    roll_number = request.form["roll_number"]
    completed_class = request.form["completed_class"]
    school_name = request.form["school_name"]
    dob = request.form["dob"]

    tamil = int(request.form["tamil"])
    english = int(request.form["english"])
    mathematics = int(request.form["mathematics"])
    science = int(request.form["science"])
    social_science = int(request.form["social_science"])

    total = tamil + english + mathematics + science + social_science
    percentage = total / 5

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tenth_details
        (user_email, full_name, roll_number, completed_class, school_name, dob,
         tamil, english, mathematics, science, social_science, total, percentage)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        email, full_name, roll_number, completed_class, school_name, dob,
        tamil, english, mathematics, science, social_science, total, percentage
    ))

    conn.commit()
    conn.close()

    flash("10th marks saved successfully!", "success")
    return redirect("/tenth_result")

#12th
@app.route("/submit_cse", methods=["POST"])
def submit_cse():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    dob = request.form["dob"]
    age = request.form["age"]
    school_name = request.form["school_name"]
    tamil = int(request.form["tamil"])
    english = int(request.form["english"])
    maths = int(request.form["maths"])
    physics = int(request.form["physics"])
    chemistry = int(request.form["chemistry"])
    computer_science = int(request.form["computer_science"])

    total = tamil + english + maths + physics + chemistry + computer_science
    percentage = total / 6
    cutoff = maths + (physics / 2) + (chemistry / 2)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO twelfth_cse
        (first_name,last_name,dob,age,school_name,
         tamil, english, maths, physics, chemistry, computer_science,
         total, percentage, cutoff)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
    """, (
        first_name,last_name,dob,age,school_name,
        tamil, english, maths, physics, chemistry, computer_science,
        total, percentage, cutoff
    ))

    conn.commit()
    conn.close()
    
    result = analyze_cse()
    
    return render_template(
        "12thCSE.html",
        result=result,
        college_links = COLLEGE_LINKS
    )

@app.route("/submit_bio", methods=["POST"])
def submit_bio():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    dob = request.form["dob"]
    age = request.form["age"]
    school_name = request.form["school_name"]

    tamil = int(request.form["tamil"])
    english = int(request.form["english"])
    maths = int(request.form["maths"])
    physics = int(request.form["physics"])
    chemistry = int(request.form["chemistry"])
    biology = int(request.form["biology"])

    total = tamil + english + maths + physics + chemistry + biology
    percentage = total / 6
    cutoff = biology + (physics / 2) + (chemistry / 2)

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO twelfth_bio
        (first_name,last_name,dob,age,school_name,
         tamil, english, maths, physics, chemistry, biology,
         total, percentage, cutoff)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
    """, (
        first_name,last_name,dob,age,school_name,
        tamil, english, maths, physics, chemistry, biology,
        total, percentage, cutoff
    ))

    conn.commit()
    conn.close()

    result = analyze_bio()

    return render_template(
        "12THBIO.html",
        result=result,
        college_links=COLLEGE_LINKS
    )


@app.route("/submit_commerce", methods=["POST"])
def submit_commerce():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    dob = request.form["dob"]
    age = request.form["age"]
    school_name = request.form["school_name"]

    tamil = int(request.form["tamil"])
    english = int(request.form["english"])
    commerce = int(request.form["commerce"])
    accountancy = int(request.form["accountancy"])
    economics = int(request.form["economics"])
    computer_applications = int(request.form["computer_applications"])

    total = tamil + english + commerce + accountancy + economics + computer_applications
    percentage = total / 6

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO twelfth_commerce
        (first_name,last_name,dob,age,school_name,
         tamil, english, commerce, accountancy, economics, computer_applications,
         total, percentage)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
    """, (
       first_name,last_name,dob,age,school_name,
        tamil, english, commerce, accountancy, economics, computer_applications,
        total, percentage
    ))

    conn.commit()
    conn.close()

    result = analyze_commerce()

    return render_template(
        "12thcomm.html",
        result=result,
        college_links=COLLEGE_LINKS
    )

@app.route("/submit_bm", methods=["POST"])
def submit_bm():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    dob = request.form["dob"]
    age = request.form["age"]
    school_name = request.form["school_name"]

    tamil = int(request.form["tamil"])
    english = int(request.form["english"])
    economics = int(request.form["economics"])
    statistics = int(request.form["statistics"])
    business_maths = int(request.form["business_maths"])
    accountancy = int(request.form["accountancy"])

    total = tamil + english + economics + statistics + business_maths + accountancy
    percentage = total / 6

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO twelfth_bm
        (first_name,last_name,dob,age,school_name,
         tamil, english, economics, statistics, business_maths, accountancy,
         total, percentage)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?)
    """, (
        first_name,last_name,dob,age,school_name,
        tamil, english, economics, statistics, business_maths, accountancy,
        total, percentage
    ))

    conn.commit()
    conn.close()

    result = analyze_bm()

    return render_template(
        "12thBM.html",
        result=result,
        college_links=COLLEGE_LINKS
    )
    
@app.route("/tenth_result")
def tenth_result():

    if "email" not in session:
        return redirect("/login")

    result = analyze_10th_marks(session["email"])

    return render_template(
        "tenth_result.html",
        result=result
    )
# =========================
# 15 COLLEGE DETAIL PAGES
# =========================

@app.route("/college/anna")
def clg_anna():
    return render_template("clg_1anna.html")

@app.route("/college/rec")
def clg_rec():
    return render_template("clg_2rec.html")

@app.route("/college/saveetha")
def clg_saveetha():
    return render_template("clg_3saveetha.html")

@app.route("/college/mit")
def clg_mit():
    return render_template("clg_4mit.html")

@app.route("/college/srm")
def clg_srm():
    return render_template("clg_5srm.html")

@app.route("/college/loyola")
def clg_loyola():
    return render_template("clg_6loyola.html")

@app.route("/college/mcc")
def clg_mcc():
    return render_template("clg_7mcc.html")

@app.route("/college/stanley")
def clg_stanley():
    return render_template("clg_8stanely.html")

@app.route("/college/hindustan")
def clg_hindustan():
    return render_template("clg_9hindu.html")

@app.route("/college/mgr")
def clg_mgr():
    return render_template("clg_10mgr.html")

@app.route("/college/guru")
def clg_guru():
    return render_template("clg_11guru.html")

@app.route("/college/sathyabama")
def clg_sathyabama():
    return render_template("clg_12sathya.html")

@app.route("/college/panimalar")
def clg_panimalar():
    return render_template("clg_13panimalar.html")

@app.route("/college/vit")
def clg_vit():
    return render_template("clg_14vit.html")

@app.route("/college/ssn")
def clg_ssn():
    return render_template("clg_15ssn.html")
@app.route("/college/vinayaka")
def clg_vinayaka():
    return render_template("clg_16Vinayaka.html")


@app.route("/college/apollo")
def clg_apollo():
    return render_template("clg_17appalo.html")


@app.route("/college/sriramachandra")
def clg_sriramachandra():
    return render_template("clg_18sriram.html")


@app.route("/college/meenakshi")
def clg_meenakshi():
    return render_template("clg_19meen.html")


@app.route("/college/jss")
def clg_jss():
    return render_template("clg_20jss.html")

if __name__ == "__main__":
    app.run(debug=True)
    