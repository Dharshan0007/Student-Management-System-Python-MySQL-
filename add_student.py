from db_connection import get_connection

def add_student():
    conn = get_connection()
    cursor = conn.cursor()

    name = input('Enter name :')
    age = int(input('Enter age :'))
    course = input('Enter course :')

    query = 'INSERT INTO students(name, age, course) VALUES (%s, %s, %s)'
    values = (name, age, course)
    cursor.execute(query, values)
    conn.commit()
    print('Student added successfully')

    cursor.close()
    conn.close()
