def add_note():
    print("\n--- Add Note ---")
    subject = input("Enter subject name: ")
    note = input("Enter note content: ")

    with open("data/notes.txt", "a") as file:
        file.write(f"{subject}: {note}\n")

    print("Note saved successfully.")


def view_notes():
    print("\n--- Saved Notes ---")

    try:
        with open("data/notes.txt", "r") as file:
            notes = file.readlines()

            if not notes:
                print("No notes found.")
                return

            for n in notes:
                print(n.strip())
    except FileNotFoundError:
        print("No notes file found.")
