def calculate_attendance():
    print("\n--- Attendance Calculator ---")

    total_classes = int(input("Enter total number of classes: "))
    attended_classes = int(input("Enter number of classes attended: "))

    if attended_classes > total_classes:
        print("Error: Attended classes cannot be more than total classes.")
        return

    percentage = (attended_classes / total_classes) * 100
    percentage = round(percentage, 2)

    print(f"Attendance Percentage: {percentage}%")

    if percentage < 75:
        print("Warning: Attendance below 75%")
    else:
        print("Attendance is satisfactory.")

    # Save to file
    with open("data/attendance.txt", "a") as file:
        file.write(f"Attendance: {percentage}%\n")

    print("Attendance saved successfully.")
