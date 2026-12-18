import sqlite3

MAIN_DB = "database.db"
DEGREES_DB = "datasets12/degrees.db"
CAREERS_DB = "datasets12/careers.db"
COLLEGES_DB = "datasets12/colleges.db"
ROADMAP_DB = "datasets12/roadmap.db"


def get_latest_student(table_name):
    conn = sqlite3.connect(MAIN_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute(f"""
        SELECT *
        FROM {table_name}
        ORDER BY id DESC
        LIMIT 1
    """)

    student = cursor.fetchone()
    conn.close()

    if student:
        return dict(student)
    return None


def get_degrees(stream, value, mode):
    conn = sqlite3.connect(DEGREES_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if mode == "cutoff":
        cursor.execute("""
            SELECT degree
            FROM degrees
            WHERE stream=?
            AND ? BETWEEN min_cutoff AND max_cutoff
            ORDER BY min_cutoff DESC
            LIMIT 4
        """, (stream, value))
    else:
        cursor.execute("""
            SELECT degree
            FROM degrees
            WHERE stream=?
            AND ? BETWEEN min_percentage AND max_percentage
            ORDER BY min_percentage DESC
            LIMIT 4
        """, (stream, value))

    rows = cursor.fetchall()
    conn.close()

    return [row["degree"] for row in rows]


def get_careers(degrees):
    careers = []

    conn = sqlite3.connect(CAREERS_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    for degree in degrees:
        cursor.execute("""
            SELECT career_options
            FROM careers
            WHERE degree=?
        """, (degree,))

        row = cursor.fetchone()

        if row:
            careers.append({
                "degree": degree,
                "career": row["career_options"]
            })

    conn.close()
    return careers


def get_colleges(degrees, value, mode):
    colleges = []

    conn = sqlite3.connect(COLLEGES_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    for degree in degrees:
        if mode == "cutoff":
            cursor.execute("""
                SELECT *
                FROM colleges
                WHERE degree=?
                AND ? BETWEEN min_cutoff AND max_cutoff
                ORDER BY min_cutoff DESC
                LIMIT 3
            """, (degree, value))
        else:
            cursor.execute("""
                SELECT *
                FROM colleges
                WHERE degree=?
                AND ? BETWEEN min_percentage AND max_percentage
                ORDER BY min_percentage DESC
                LIMIT 3
            """, (degree, value))

        rows = cursor.fetchall()

        for r in rows:
            colleges.append({
                "degree": degree,
                "college": r["college_name"],
                "location": r["location"],
                "min_cutoff": r["min_cutoff"],
                "max_cutoff": r["max_cutoff"],
                "min_percentage": r["min_percentage"],
                "max_percentage": r["max_percentage"]
            })

    conn.close()
    return colleges[:6]


def get_roadmap(degrees):
    roadmap = []

    conn = sqlite3.connect(ROADMAP_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    for degree in degrees:
        cursor.execute("""
            SELECT roadmap_steps
            FROM roadmap
            WHERE degree=?
        """, (degree,))

        row = cursor.fetchone()

        if row:
            roadmap.append({
                "degree": degree,
                "steps": row["roadmap_steps"]
            })

    conn.close()
    return roadmap


def analyze_12th(table_name, stream, mode):
    student = get_latest_student(table_name)

    if student is None:
        return None

    if mode == "cutoff":
        value = student["cutoff"]
    else:
        value = student["percentage"]

    degrees = get_degrees(stream, value, mode)
    careers = get_careers(degrees)
    colleges = get_colleges(degrees, value, mode)
    roadmap = get_roadmap(degrees)

    return {
        "student": student,
        "stream": stream,
        "mode": mode,
        "value": value,
        "degrees": degrees,
        "careers": careers,
        "colleges": colleges,
        "roadmap": roadmap
    }


def analyze_cse():
    return analyze_12th("twelfth_cse", "CSE", "cutoff")


def analyze_bio():
    return analyze_12th("twelfth_bio", "BIO", "cutoff")


def analyze_commerce():
    return analyze_12th("twelfth_commerce", "COMMERCE", "percentage")


def analyze_bm():
    return analyze_12th("twelfth_bm", "BM", "percentage")