import os

def get_document_statistics(filename):
    """Reads entire file and returns (line_count, word_count, char_count)"""
    with open(filename, 'r') as file:
        content = file.read()

    lines = content.splitlines()
    line_count = len(lines)
    word_count = len(content.split())
    char_count = len(content)

    return (line_count, word_count, char_count)

def display_document(filename):
    """Reads and prints each line prefixed by its line number"""
    with open(filename, 'r') as file:
        lines = file.readlines()

    for i in range(len(lines)):
        
        print(f"{i+1} | {lines[i].rstrip()}")


filename = "document.txt"
if not os.path.exists(filename):
    with open(filename, 'w') as file:
        file.write("Artificial Intelligence is transforming modern industries.\n")
        file.write("Python provides powerful libraries for text processing and data analysis.\n")
        file.write("Developers use file handling to store and retrieve persistent records.\n")
        file.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")

while True:
    print("\n" + "="*50)
    print("DOCUMENT STATISTICS ANALYZER")
    print("="*50)
    print("Select an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    print("="*50)

    choice = input("Enter choice (1-3): ")

    if choice == "1":
        if not os.path.exists(filename):
            print("Error: document.txt not found!")
        else:
            line_count, word_count, char_count = get_document_statistics(filename)
            print("\n" + "-"*50)
            print("DOCUMENT REPORT")
            print("-"*50)
            print(f"Target File    : {filename}")
            print(f"Total Lines    : {line_count}")
            print(f"Total Words    : {word_count}")
            print(f"Total Characters : {char_count}")

    elif choice == "2":
        if not os.path.exists(filename):
            print("Error: document.txt not found!")
        else:
            print("\n" + "-"*50)
            print(f"DOCUMENT CONTENT ({filename})")
            print("-"*50)
            display_document(filename)

    elif choice == "3":
        print("\nThank you for using Document Statistics Analyzer, Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2 or 3.")