def calculate_gpa():
    print("\n--- GPA / SGPA Calculator ---")

    try:
        subjects = int(input("Enter number of subjects: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    total_points = 0
    total_credits = 0

    for i in range(subjects):
        print(f"\nSubject {i+1}")
        credits = float(input("Enter credits: "))
        grade_point = float(input("Enter grade point (0-10): "))

        total_points += credits * grade_point
        total_credits += credits

    gpa = total_points / total_credits
    print(f"\nYour GPA / SGPA is: {gpa:.2f}")

    with open("data/gpa_records.txt", "a") as file:
        file.write(f"GPA: {gpa}\n")

    print("GPA saved successfully.")
