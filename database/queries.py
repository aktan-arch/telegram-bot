from database.main_db import get_connection

def add_user(name, age, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, age, phone) VALUES (?, ?, ?)",
        (name, age, phone)
    )
    conn.commit()
    conn.close()



def add_course(phone, course, level):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO courses (phone, course, level) VALUES (?, ?, ?)",
        (phone, course, level)
    )
    conn.commit()
    conn.close()

def get_joined_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT users.name, users.age, users.phone, courses.course, courses.level
        FROM users
        INNER JOIN courses ON users.phone = courses.phone
    """)
    result = cursor.fetchall()
    conn.close()
    return result    