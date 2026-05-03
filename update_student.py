from db_connection import get_connection

def update_student():
    conn = get_connection()
    cursor = conn.cursor()

    student_id = int(input('Enter id to Update :'))
    name = input('Enter name :')
    age = int(input('Enter age :'))
    course = input('Enter course :')

    query = 'UPDATE students SET name=%s, age=%s, course=%s WHERE id=%s'
    values = (name, age, course, student_id)
    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount > 0:
        print('Student data Updated Successfully')
    else:
        print('Student not found')

    cursor.close()
    conn.close()
