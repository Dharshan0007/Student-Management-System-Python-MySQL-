from db_connection import get_connection

def view_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM students')
    records = cursor.fetchall()

    print("\n Student's List")
    for row in records:
        print(f'ID:{row[0]}, Name:{row[1]}, Age:{row[2]}, Course:{row[3]}')

    cursor.close()
    conn.close()
