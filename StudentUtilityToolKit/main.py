from gpa_calculator import calculate_gpa
from attendance import calculate_attendance
from deadlines import add_deadline, view_deadlines
from notes import add_note, view_notes
def show_menu():
    print("\n=== Student Utility Toolkit ===")
    print("1. GPA / SGPA Calculator")
    print("2. Attendance Calculator")
    print("3. Deadline Reminder")
    print("4. Notes Organizer")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            calculate_gpa()
        elif choice == "2":
            calculate_attendance()
        elif choice == "3":
            print("\n1. Add Deadline")
            print("2. View Deadlines")
            sub_choice = input("Enter choice: ")
            if sub_choice == "1":
                add_deadline()
            elif sub_choice == "2":
                view_deadlines()
        elif choice == "4":
            print("\n1. Add Note")
            print("2. View Notes")
            sub_choice = input("Enter choice: ")
            if sub_choice == "1":
                add_note()
            elif sub_choice == "2":
                view_notes()
            else:
                print("Invalid choice.")
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
