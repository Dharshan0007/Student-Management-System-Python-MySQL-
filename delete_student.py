from db_connection import get_connection

def delete_student():
    conn = get_connection()
    cursor = conn.cursor()

    student_id = int(input('Enter the student id to delete :'))

    query = 'DELETE FROM students WHERE id=%s'
    values = (student_id,)
    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount > 0:
        print(f'Deleted Student id - {student_id} Successfully')
    else:
        print('Student not Found')

    cursor.close()
    conn.close()
