from database import connect

def add_student(name, marks):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students VALUES (?, ?)", (name, marks))
    conn.commit()
    conn.close()

def get_students():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return data

def delete_student(name):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE name=?", (name,))
    conn.commit()
    conn.close()

def update_student(name, marks):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET marks=? WHERE name=?", (marks, name))
    conn.commit()
    conn.close()

def search_student(name):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    data = cursor.fetchall()
    conn.close()
    return data