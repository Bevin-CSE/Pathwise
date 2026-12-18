import os
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    flash,
    session
)

from db import get_db_connection
from pg8000 import dbapi
from dotenv import load_dotenv
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from ai_engine import analyze_10th_marks
from ai_engine_12th import (
    analyze_cse,
    analyze_bio,
    analyze_commerce,
    analyze_bm
)

load_dotenv()

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not configured")


# =========================
# AUTHENTICATION
# =========================

def verify_password(stored_password, entered_password):
    try:
        return check_password_hash(stored_password, entered_password)
    except (ValueError, TypeError):
        return False


def login_required(route_function):
    @wraps(route_function)
    def wrapper(*args, **kwargs):
        if "email" not in session:
            flash("Please login to continue.", "error")
            return redirect("/login")

        return route_function(*args, **kwargs)

    return wrapper


# =========================
# COLLEGE LINKS
# =========================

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
    "SSN College of Engineering": "/college/ssn",
    "Vinayaka Mission Homeopathy College": "/college/vinayaka",
    "Apollo College of Nursing": "/college/apollo",
    "Sri Ramachandra University": "/college/sriramachandra",
    "Meenakshi Academy of Higher Education": "/college/meenakshi",
    "JSS College of Pharmacy": "/college/jss"
}


# =========================
# UPLOAD CONFIGURATION
# =========================

UPLOAD_FOLDER = "uploads/marksheets"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("home.html")


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        level = request.form.get("level")

        if not level:
            return render_template(
                "login.html",
                error="Please select your completed course"
            )

        email = request.form["email"].strip().lower()
        password = request.form["password"]

        conn = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT completed_course, password
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            user = cursor.fetchone()

        except Exception:
            app.logger.exception("Login database error")

            return render_template(
                "login.html",
                error="Unable to login. Please try again."
            )

        finally:
            if conn:
                conn.close()

        if user and verify_password(user[1], password):

            course = user[0]

            if course != level:
                return render_template(
                    "login.html",
                    error="Selected Course Does Not Match"
                )

            session.clear()
            session["email"] = email
            session["course"] = course

            flash(
                "Welcome to PATHWISE! Login Successful.",
                "success"
            )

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

    return render_template(
        "login.html",
        success=success
    )


# =========================
# SIGNUP
# =========================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        firstname = request.form["firstname"].strip()
        lastname = request.form["lastname"].strip()
        age = request.form["age"]
        dob = request.form["dob"]
        phone = request.form["phone"]
        country = request.form["country"]
        completed_course = request.form["completed_course"]

        email = request.form["email"].strip().lower()

        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = None

        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO users
                (
                    firstname,
                    lastname,
                    age,
                    dob,
                    phone,
                    country,
                    completed_course,
                    email,
                    password
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    firstname,
                    lastname,
                    age,
                    dob,
                    phone,
                    country,
                    completed_course,
                    email,
                    hashed_password
                )
            )

            conn.commit()

        except dbapi.IntegrityError:

            if conn:
                conn.rollback()

            return render_template(
                "signup.html",
                error="Email already registered"
            )

        except Exception:
            if conn:
                conn.rollback()

            app.logger.exception("Signup database error")

            return render_template(
                "signup.html",
                error="Unable to create account. Please try again."
            )

        finally:
            if conn:
                conn.close()

        return redirect("/login?success=1")

    return render_template("signup.html")


# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged out successfully.", "success")

    return redirect("/login")


# =========================
# DASHBOARDS
# =========================

@app.route("/dashboard10")
@login_required
def dashboard10():
    return render_template("dashboard10.html")


@app.route("/dashboard12")
@login_required
def dashboard12():
    return render_template("dashboard12.html")


@app.route("/12thCSE")
@login_required
def cse_page():
    return render_template("12thCSE.html")


@app.route("/12THBIO")
@login_required
def bio_page():
    return render_template("12THBIO.html")


@app.route("/12thcomm")
@login_required
def comm_page():
    return render_template("12thcomm.html")


@app.route("/12thBM")
@login_required
def bm_page():
    return render_template("12thBM.html")


@app.route("/dashboardUG")
@login_required
def dashboardUG():
    return render_template("dashboardUG.html")


@app.route("/dashboardPG")
@login_required
def dashboardPG():
    return render_template("dashboardPG.html")


# ==================================================
# 10TH STANDARD MARKS SUBMISSION
# ==================================================

@app.route("/submit_marksheet", methods=["POST"])
@login_required
def submit_marksheet():

    email = session["email"]

    try:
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

        marks = [
            tamil,
            english,
            mathematics,
            science,
            social_science
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            flash("Marks must be between 0 and 100.", "error")
            return redirect("/dashboard10")

        total = sum(marks)
        percentage = total / 5

        conn = get_db_connection()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO tenth_details
                (
                    user_email,
                    full_name,
                    roll_number,
                    completed_class,
                    school_name,
                    dob,
                    tamil,
                    english,
                    mathematics,
                    science,
                    social_science,
                    total,
                    percentage
                )
                VALUES (
                    %s, %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s
                )
                """,
                (
                    email,
                    full_name,
                    roll_number,
                    completed_class,
                    school_name,
                    dob,
                    tamil,
                    english,
                    mathematics,
                    science,
                    social_science,
                    total,
                    percentage
                )
            )

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        flash(
            "10th marks saved successfully!",
            "success"
        )

        return redirect("/tenth_result")

    except ValueError:
        flash("Please enter valid numerical marks.", "error")
        return redirect("/dashboard10")

    except Exception:
        app.logger.exception("10th marks submission error")

        flash(
            "Unable to save marks. Please try again.",
            "error"
        )

        return redirect("/dashboard10")


# ==================================================
# 12TH CSE SUBMISSION
# ==================================================

@app.route("/submit_cse", methods=["POST"])
@login_required
def submit_cse():

    email = session["email"]

    try:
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

        marks = [
            tamil,
            english,
            maths,
            physics,
            chemistry,
            computer_science
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            flash("Marks must be between 0 and 100.", "error")
            return redirect("/12thCSE")

        total = sum(marks)
        percentage = total / 6

        cutoff = maths + (physics / 2) + (chemistry / 2)

        conn = get_db_connection()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO twelfth_cse
                (
                    user_email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    maths,
                    physics,
                    chemistry,
                    computer_science,
                    total,
                    percentage,
                    cutoff
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
                """,
                (
                    email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    maths,
                    physics,
                    chemistry,
                    computer_science,
                    total,
                    percentage,
                    cutoff
                )
            )

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        result = analyze_cse(email)

        return render_template(
            "12thCSE.html",
            result=result,
            college_links=COLLEGE_LINKS
        )

    except ValueError:
        flash("Please enter valid numerical marks.", "error")
        return redirect("/12thCSE")

    except Exception:
        app.logger.exception("CSE submission error")

        flash("Unable to process CSE marks.", "error")

        return redirect("/12thCSE")


# ==================================================
# 12TH BIO SUBMISSION
# ==================================================

@app.route("/submit_bio", methods=["POST"])
@login_required
def submit_bio():

    email = session["email"]

    try:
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

        marks = [
            tamil,
            english,
            maths,
            physics,
            chemistry,
            biology
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            flash("Marks must be between 0 and 100.", "error")
            return redirect("/12THBIO")

        total = sum(marks)
        percentage = total / 6

        cutoff = biology + (physics / 2) + (chemistry / 2)

        conn = get_db_connection()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO twelfth_bio
                (
                    user_email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    maths,
                    physics,
                    chemistry,
                    biology,
                    total,
                    percentage,
                    cutoff
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
                """,
                (
                    email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    maths,
                    physics,
                    chemistry,
                    biology,
                    total,
                    percentage,
                    cutoff
                )
            )

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        result = analyze_bio(email)

        return render_template(
            "12THBIO.html",
            result=result,
            college_links=COLLEGE_LINKS
        )

    except ValueError:
        flash("Please enter valid numerical marks.", "error")
        return redirect("/12THBIO")

    except Exception:
        app.logger.exception("Biology submission error")

        flash("Unable to process Biology marks.", "error")

        return redirect("/12THBIO")


# ==================================================
# 12TH COMMERCE SUBMISSION
# ==================================================

@app.route("/submit_commerce", methods=["POST"])
@login_required
def submit_commerce():

    email = session["email"]

    try:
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
        computer_applications = int(
            request.form["computer_applications"]
        )

        marks = [
            tamil,
            english,
            commerce,
            accountancy,
            economics,
            computer_applications
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            flash("Marks must be between 0 and 100.", "error")
            return redirect("/12thcomm")

        total = sum(marks)
        percentage = total / 6

        conn = get_db_connection()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO twelfth_commerce
                (
                    user_email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    commerce,
                    accountancy,
                    economics,
                    computer_applications,
                    total,
                    percentage
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s
                )
                """,
                (
                    email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    commerce,
                    accountancy,
                    economics,
                    computer_applications,
                    total,
                    percentage
                )
            )

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        result = analyze_commerce(email)

        return render_template(
            "12thcomm.html",
            result=result,
            college_links=COLLEGE_LINKS
        )

    except ValueError:
        flash("Please enter valid numerical marks.", "error")
        return redirect("/12thcomm")

    except Exception:
        app.logger.exception("Commerce submission error")

        flash("Unable to process Commerce marks.", "error")

        return redirect("/12thcomm")


# ==================================================
# 12TH BUSINESS MATHS SUBMISSION
# ==================================================

@app.route("/submit_bm", methods=["POST"])
@login_required
def submit_bm():

    email = session["email"]

    try:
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

        marks = [
            tamil,
            english,
            economics,
            statistics,
            business_maths,
            accountancy
        ]

        if any(mark < 0 or mark > 100 for mark in marks):
            flash("Marks must be between 0 and 100.", "error")
            return redirect("/12thBM")

        total = sum(marks)
        percentage = total / 6

        conn = get_db_connection()

        try:
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO twelfth_bm
                (
                    user_email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    economics,
                    statistics,
                    business_maths,
                    accountancy,
                    total,
                    percentage
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s
                )
                """,
                (
                    email,
                    first_name,
                    last_name,
                    dob,
                    age,
                    school_name,
                    tamil,
                    english,
                    economics,
                    statistics,
                    business_maths,
                    accountancy,
                    total,
                    percentage
                )
            )

            conn.commit()

        except Exception:
            conn.rollback()
            raise

        finally:
            conn.close()

        result = analyze_bm(email)

        return render_template(
            "12thBM.html",
            result=result,
            college_links=COLLEGE_LINKS
        )

    except ValueError:
        flash("Please enter valid numerical marks.", "error")
        return redirect("/12thBM")

    except Exception:
        app.logger.exception("Business Maths submission error")

        flash("Unable to process Business Maths marks.", "error")

        return redirect("/12thBM")


# ==================================================
# 10TH RESULT
# ==================================================

@app.route("/tenth_result")
@login_required
def tenth_result():

    email = session["email"]

    try:
        result = analyze_10th_marks(email)

        return render_template(
            "tenth_result.html",
            result=result
        )

    except Exception:
        app.logger.exception("10th result error")

        flash("Unable to load your result.", "error")

        return redirect("/dashboard10")


# ==================================================
# COLLEGE DETAIL PAGES
# ==================================================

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


# ==================================================
# APPLICATION START
# ==================================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )