import os

def search_keyword(filename, keyword):
    """Searches keyword line by line, case-insensitive"""
    with open(filename, 'r') as file:
        lines = file.readlines()

    total_count = 0

    for i in range(len(lines)):
        line = lines[i]
        
        count = line.lower().count(keyword.lower())
        if count > 0:
            print(f"Line {i+1} ({count} match): {line.strip()}")
            total_count = total_count + count

    print(f"\n[SUMMARY] Total occurrences of '{keyword}' : {total_count}")

def display_document(filename):
    """Reads and displays all text lines"""
    with open(filename, 'r') as file:
        lines = file.readlines()

    for i in range(len(lines)):
        print(f"{i+1} | {lines[i].rstrip()}")


filename = "report.txt"


if not os.path.exists(filename):
    with open(filename, 'w') as file:
        file.write("Annual Technology and AI Progress Report.\n")
        file.write("The adoption of Artificial Intelligence accelerated across all business units.\n")
        file.write("AI algorithms improved diagnostic accuracy in Healthcare operations.\n")
        file.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
        file.write("The company plans further investments in AI research and machine learning.\n")

while True:
    print("\n" + "="*50)
    print("KEYWORD SEARCH UTILITY")
    print("="*50)
    print("Select an operation:")
    print("1. Search Keyword In Document")
    print("2. View Full Document")
    print("3. Exit")
    print("="*50)

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        if not os.path.exists(filename):
            print("Error: report.txt not found!")
        else:
            keyword = input("Enter keyword to search: ")
            print(f"\n--- Search Results for '{keyword}' ---")
            search_keyword(filename, keyword)

    elif choice == "2":
        if not os.path.exists(filename):
            print("Error: report.txt not found!")
        else:
            print(f"\n--- Full Report Document ({filename}) ---")
            display_document(filename)

    elif choice == "3":
        print("\nThank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")