import os

def store_student(filename, name, marks):
    """Opens file in append mode and adds new record"""
    with open(filename, 'a') as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")

def display_and_calculate_average(filename):
    """Reads all records, displays table and calculates average"""
    if not os.path.exists(filename):
        print("No records found! File does not exist.")
        return

    with open(filename, 'r') as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("No records found!")
        return

    print("\n" + "-"*40)
    print("STUDENT MARKS LEDGER")
    print("-"*40)
    print(f"{'No.':<5} {'Student Name':<15} {'Marks Obtained'}")
    print("-"*40)

    marks_list = []

    for i in range(len(lines)):
        line = lines[i].strip()
        if line == "":
            continue
        
        parts = line.split(',')
        name = parts[0]
        marks = int(parts[1])
        marks_list.append(marks)
        print(f"{i+1:<5} {name:<15} {marks}")

    print("-"*40)
    total_students = len(marks_list)
    total_marks = sum(marks_list)
    average = total_marks / total_students

    print(f"Total Students : {total_students}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("-"*40)


filename = "student_marks.txt"


if not os.path.exists(filename):
    with open(filename, 'w') as file:
        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")

while True:
    print("\n" + "="*50)
    print("STUDENT MARKS FILE HANDLING TOOL")
    print("="*50)
    print("Select an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")
    print("="*50)

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)

    elif choice == "2":
        name = input("Enter Student Name: ")
        try:
            marks = int(input("Enter Marks (0-100): "))
            if marks < 0 or marks > 100:
                print("Invalid marks! Marks must be between 0 and 100.")
            else:
                store_student(filename, name, marks)
        except ValueError:
            print("Invalid input! Please enter integer marks.")

    elif choice == "3":
        print("\nThank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")