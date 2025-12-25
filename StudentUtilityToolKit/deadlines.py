def add_deadline():
    print("\n--- Add Deadline ---")
    task = input("Enter task name: ")
    due_date = input("Enter due date (DD-MM-YYYY): ")

    with open("data/deadlines.txt", "a") as file:
        file.write(f"{task} | {due_date}\n")

    print("Deadline saved successfully.")


def view_deadlines():
    print("\n--- Upcoming Deadlines ---")

    try:
        with open("data/deadlines.txt", "r") as file:
            deadlines = file.readlines()

            if not deadlines:
                print("No deadlines found.")
                return

            for d in deadlines:
                print(d.strip())
    except FileNotFoundError:
        print("No deadline file found.")
