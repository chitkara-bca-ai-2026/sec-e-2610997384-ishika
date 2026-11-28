import os

def append_entry(filename, entry):
    with open(filename, 'a') as file:
        file.write(entry + "\n")
    print(f"[SUCCESS] New entry logged to '{filename}'.")

def display_log(filename):
    if not os.path.exists(filename):
        print("No log entries found! File does not exist.")
        return

    with open(filename, 'r') as file:
        lines = file.readlines()

    if not lines:
        print("Log file is empty!")
        return

    print("\n" + "-"*40)
    print("DAILY LOG BOOK")
    print("-"*40)
    for index, line in enumerate(lines, start=1):
        print(f"[{index:02d}] {line.strip()}")
    print(f"\nTotal Logged Entries: {len(lines)}")
    print("-"*40)

def main():
    filename = "daily_log.txt"

    if not os.path.exists(filename):
        with open(filename, 'w') as file:
            file.write("09:00 AM - System server startup verified.\n")
            file.write("10:30 AM - Morning attendance synchronized.\n")

    while True:
        print("\n" + "="*50)
        print("OFFICE DAILY LOG BOOK")
        print("="*50)
        print("Select an operation:")
        print("1. Add Log Entry")
        print("2. Display Complete Log")
        print("3. Exit")
        print("="*50)

        choice = input("Enter choice (1-3): ")

        if choice == "1":
            entry = input("Enter log entry: ").strip()
            if entry:
                append_entry(filename, entry)
            else:
                print("Entry cannot be empty!")

        elif choice == "2":
            display_log(filename)

        elif choice == "3":
            print("\nThank you for using the Daily Log Book. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()