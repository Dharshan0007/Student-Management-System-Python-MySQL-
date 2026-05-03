from add_student import add_student
from view_students import view_students
from update_student import update_student
from delete_student import delete_student
from exit_program import exit_program

def menu():
    while True:
        print('\n Student Management System ')
        print('1. Add Student')
        print('2. View Student List')
        print('3. Update Student data')
        print('4. Delete Student data')
        print('5. Exit')

        choice = int(input('Enter choice :'))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            update_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            exit_program()
            break
        else:
            print('Invalid choice')

menu()
