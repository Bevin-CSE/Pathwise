import sqlite3

from db import get_db_connection


# ==========================================
# DATABASE PATHS
# These are reference SQLite databases
# ==========================================

DEGREES_DB = "datasets12/degrees.db"
CAREERS_DB = "datasets12/careers.db"
COLLEGES_DB = "datasets12/colleges.db"
ROADMAP_DB = "datasets12/roadmap.db"


# ==========================================
# ALLOWED POSTGRESQL TABLES
# ==========================================

ALLOWED_TABLES = {
    "twelfth_cse",
    "twelfth_bio",
    "twelfth_commerce",
    "twelfth_bm"
}


# ==========================================
# FETCH LATEST STUDENT FROM NEON POSTGRESQL
# ==========================================

def get_latest_student(table_name, email):

    if table_name not in ALLOWED_TABLES:
        raise ValueError("Invalid student table name")

    conn = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            f"""
            SELECT *
            FROM {table_name}
            WHERE user_email = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (email,)
        )

        student = cursor.fetchone()

        if student is None:
            return None

        columns = [column[0] for column in cursor.description]

        return dict(zip(columns, student))

    finally:
        if conn:
            conn.close()


# ==========================================
# FETCH DEGREES
# SQLite reference database
# ==========================================

def get_degrees(stream, value, mode):

    conn = sqlite3.connect(DEGREES_DB)

    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()

        if mode == "cutoff":

            cursor.execute(
                """
                SELECT degree
                FROM degrees
                WHERE stream = ?
                AND ? BETWEEN min_cutoff AND max_cutoff
                ORDER BY min_cutoff DESC
                LIMIT 4
                """,
                (stream, value)
            )

        else:

            cursor.execute(
                """
                SELECT degree
                FROM degrees
                WHERE stream = ?
                AND ? BETWEEN min_percentage AND max_percentage
                ORDER BY min_percentage DESC
                LIMIT 4
                """,
                (stream, value)
            )

        rows = cursor.fetchall()

        return [row["degree"] for row in rows]

    finally:
        conn.close()


# ==========================================
# FETCH CAREERS
# SQLite reference database
# ==========================================

def get_careers(degrees):

    careers = []

    conn = sqlite3.connect(CAREERS_DB)

    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()

        for degree in degrees:

            cursor.execute(
                """
                SELECT career_options
                FROM careers
                WHERE degree = ?
                """,
                (degree,)
            )

            row = cursor.fetchone()

            if row:

                careers.append({
                    "degree": degree,
                    "career": row["career_options"]
                })

        return careers

    finally:
        conn.close()


# ==========================================
# FETCH COLLEGES
# SQLite reference database
# ==========================================

def get_colleges(degrees, value, mode):

    colleges = []

    conn = sqlite3.connect(COLLEGES_DB)

    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()

        for degree in degrees:

            if mode == "cutoff":

                cursor.execute(
                    """
                    SELECT *
                    FROM colleges
                    WHERE degree = ?
                    AND ? BETWEEN min_cutoff AND max_cutoff
                    ORDER BY min_cutoff DESC
                    LIMIT 3
                    """,
                    (degree, value)
                )

            else:

                cursor.execute(
                    """
                    SELECT *
                    FROM colleges
                    WHERE degree = ?
                    AND ? BETWEEN min_percentage AND max_percentage
                    ORDER BY min_percentage DESC
                    LIMIT 3
                    """,
                    (degree, value)
                )

            rows = cursor.fetchall()

            for row in rows:

                colleges.append({
                    "degree": degree,
                    "college": row["college_name"],
                    "location": row["location"],
                    "min_cutoff": row["min_cutoff"],
                    "max_cutoff": row["max_cutoff"],
                    "min_percentage": row["min_percentage"],
                    "max_percentage": row["max_percentage"]
                })

        return colleges[:6]

    finally:
        conn.close()


# ==========================================
# FETCH ROADMAP
# SQLite reference database
# ==========================================

def get_roadmap(degrees):

    roadmap = []

    conn = sqlite3.connect(ROADMAP_DB)

    conn.row_factory = sqlite3.Row

    try:
        cursor = conn.cursor()

        for degree in degrees:

            cursor.execute(
                """
                SELECT roadmap_steps
                FROM roadmap
                WHERE degree = ?
                """,
                (degree,)
            )

            row = cursor.fetchone()

            if row:

                roadmap.append({
                    "degree": degree,
                    "steps": row["roadmap_steps"]
                })

        return roadmap

    finally:
        conn.close()


# ==========================================
# MAIN 12TH ANALYSIS FUNCTION
# ==========================================

def analyze_12th(table_name, stream, mode, email):

    # Fetch only the logged-in user's record
    student = get_latest_student(table_name, email)

    if student is None:

        return {
            "status": "error",
            "message": "12th marks details not found"
        }

    # Get cutoff or percentage
    if mode == "cutoff":

        value = student["cutoff"]

    else:

        value = student["percentage"]

    # ======================================
    # ANALYSIS
    # ======================================

    degrees = get_degrees(stream, value, mode)

    careers = get_careers(degrees)

    colleges = get_colleges(degrees, value, mode)

    roadmap = get_roadmap(degrees)

    # ======================================
    # FINAL RESULT
    # ======================================

    return {
        "status": "success",
        "student": student,
        "stream": stream,
        "mode": mode,
        "value": value,
        "degrees": degrees,
        "careers": careers,
        "colleges": colleges,
        "roadmap": roadmap
    }


# ==========================================
# CSE ANALYSIS
# ==========================================

def analyze_cse(email):

    return analyze_12th(
        "twelfth_cse",
        "CSE",
        "cutoff",
        email
    )


# ==========================================
# BIOLOGY ANALYSIS
# ==========================================

def analyze_bio(email):

    return analyze_12th(
        "twelfth_bio",
        "BIO",
        "cutoff",
        email
    )


# ==========================================
# COMMERCE ANALYSIS
# ==========================================

def analyze_commerce(email):

    return analyze_12th(
        "twelfth_commerce",
        "COMMERCE",
        "percentage",
        email
    )


# ==========================================
# BUSINESS MATHEMATICS ANALYSIS
# ==========================================

def analyze_bm(email):

    return analyze_12th(
        "twelfth_bm",
        "BM",
        "percentage",
        email
    )