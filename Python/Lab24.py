import csv
import os

def read_all_students(filename):
    """Reads CSV file and prints all rows in tabular format"""
    with open(filename, 'r', newline='') as file:
        reader = csv.DictReader(file)
        print(f"\n{'Roll No':<10} {'Name':<12} {'Subject':<10} {'Marks'}")
        print("-"*45)
        count = 0
        for row in reader:
            print(f"{row['RollNo']:<10} {row['Name']:<12} {row['Subject']:<10} {row['Marks']}")
            count = count + 1
        print("-"*45)
        print(f"Total Records: {count}")

def filter_students_above_threshold(filename, threshold=50):
    """Reads CSV and displays only students with Marks > threshold"""
    with open(filename, 'r', newline='') as file:
        reader = csv.DictReader(file)
        print(f"\n{'Roll No':<10} {'Name':<12} {'Subject':<10} {'Marks'}")
        print("-"*45)
        count = 0
        for row in reader:
            if int(row['Marks']) > threshold:
                print(f"{row['RollNo']:<10} {row['Name']:<12} {row['Subject']:<10} {row['Marks']}")
                count = count + 1
        print("-"*45)
        print(f"Qualified Students Count: {count}")

filename = "students_data.csv"


if not os.path.exists(filename):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['RollNo', 'Name', 'Subject', 'Marks'])
        writer.writerow([101, 'Aman', 'Python', 85])
        writer.writerow([102, 'Riya', 'Python', 62])
        writer.writerow([103, 'Karan', 'Python', 45])
        writer.writerow([104, 'Neha', 'Python', 78])
        writer.writerow([105, 'Mohit', 'Python', 28])
        writer.writerow([106, 'Pooja', 'Python', 82])

while True:
    print("\n" + "="*50)
    print("STUDENT RESULT ANALYSIS SYSTEM")
    print("="*50)
    print("Select an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    print("="*50)

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        if not os.path.exists(filename):
            print("Error: students_data.csv not found!")
        else:
            print("\n--- ALL ENROLLED STUDENTS ---")
            read_all_students(filename)

    elif choice == "2":
        if not os.path.exists(filename):
            print("Error: students_data.csv not found!")
        else:
            print("\n--- STUDENTS WITH MARKS > 50 ---")
            filter_students_above_threshold(filename, 50)

    elif choice == "3":
        print("\nThank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")