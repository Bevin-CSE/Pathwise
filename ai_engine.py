import sqlite3
from db import get_db_connection


def analyze_10th_marks(email):

    # ==========================================
    # FETCH STUDENT MARKS FROM NEON POSTGRESQL
    # ==========================================

    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT
                tamil,
                english,
                mathematics,
                science,
                social_science,
                percentage
            FROM tenth_details
            WHERE user_email = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (email,)
        )

        data = cursor.fetchone()

    finally:
        if conn:
            conn.close()

    if not data:
        return {
            "status": "error",
            "message": "10th marks details not found"
        }

    tamil, english, maths, science, social, percentage = data

    # ==========================================
    # SUBJECT ANALYSIS
    # ==========================================

    marks = {
        "Tamil": tamil,
        "English": english,
        "Mathematics": maths,
        "Science": science,
        "Social Science": social
    }

    strongest_subject = max(marks, key=marks.get)
    weakest_subject = min(marks, key=marks.get)

    # ==========================================
    # STREAM RECOMMENDATION
    # ==========================================

    if maths >= 85 and science >= 85:

        recommended_stream = "Computer Science"

        reason = (
            "Excellent performance in Mathematics "
            "and Science."
        )

    elif science >= 85 and maths < 85:

        recommended_stream = "Biology Maths"

        reason = (
            "Strong Science performance suitable "
            "for medical and life science careers."
        )

    elif maths >= 80:

        recommended_stream = "Business Maths"

        reason = (
            "Strong analytical and mathematical skills."
        )

    elif social >= 75 and english >= 75:

        recommended_stream = "Humanities / Arts"

        reason = (
            "Good communication and social science skills."
        )

    else:

        recommended_stream = "Commerce with Computer Applications"

        reason = (
            "Balanced performance suitable for business "
            "and commerce studies."
        )

    # ==========================================
    # FETCH SUBJECTS FROM STREAMS DATABASE
    # SQLite reference database
    # ==========================================

    stream_conn = sqlite3.connect("datasets/streams.db")

    try:
        stream_cursor = stream_conn.cursor()

        stream_cursor.execute(
            """
            SELECT subjects
            FROM streams
            WHERE stream_name = ?
            """,
            (recommended_stream,)
        )

        stream_data = stream_cursor.fetchone()

        subjects = ""

        if stream_data:
            subjects = stream_data[0]

    finally:
        stream_conn.close()

    # ==========================================
    # FETCH DEGREES AND CAREERS
    # SQLite reference database
    # ==========================================

    career_conn = sqlite3.connect("datasets/careers.db")

    try:
        career_cursor = career_conn.cursor()

        career_cursor.execute(
            """
            SELECT degrees, career_options
            FROM careers
            WHERE stream_name = ?
            """,
            (recommended_stream,)
        )

        career_data = career_cursor.fetchone()

        degrees = ""
        careers = ""

        if career_data:
            degrees = career_data[0]
            careers = career_data[1]

    finally:
        career_conn.close()

    # ==========================================
    # FETCH COLLEGES
    # SQLite reference database
    # ==========================================

    if recommended_stream == "Computer Science":

        college_type = "Engineering"

    elif recommended_stream == "Biology Maths":

        college_type = "Medical"

    elif recommended_stream == "Humanities / Arts":

        college_type = "Arts and Science"

    else:

        college_type = "Engineering"

    college_conn = sqlite3.connect("datasets/colleges.db")

    try:
        college_cursor = college_conn.cursor()

        college_cursor.execute(
            """
            SELECT college_name
            FROM colleges
            WHERE category = ?
            """,
            (college_type,)
        )

        college_rows = college_cursor.fetchall()

        colleges = [row[0] for row in college_rows]

    finally:
        college_conn.close()

    # ==========================================
    # PERFORMANCE LEVEL
    # ==========================================

    if percentage >= 90:

        level = "Excellent"

    elif percentage >= 75:

        level = "Very Good"

    elif percentage >= 60:

        level = "Good"

    else:

        level = "Need Improvement"

    # ==========================================
    # FINAL RESULT
    # ==========================================

    return {
        "status": "success",
        "percentage": round(float(percentage), 2),
        "level": level,
        "strongest_subject": strongest_subject,
        "weakest_subject": weakest_subject,
        "recommended_stream": recommended_stream,
        "reason": reason,
        "subjects": subjects,
        "degrees": degrees,
        "careers": careers,
        "colleges": colleges,
        "message": f"Your performance is {level}."
    }