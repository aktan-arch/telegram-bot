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