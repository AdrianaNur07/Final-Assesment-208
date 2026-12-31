import sqlite3
from contextlib import closing

def main():
    name = input("Enter your name: ").strip() or "Friend"
    entry = input("Enter your Hijri birthday month number (1-12): ").strip()

    try:
        month_number = int(entry)
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    try:
        with closing(sqlite3.connect(DB_NAME)) as connection:
            setup_database(connection)
            result = search_month(connection, month_number)
    except (sqlite3.Error, OverflowError) as error:
        print(f"Database error: {error}")
        return

    if result is None:
        print(f"Sorry {name}, month number {month_number} does not exist in the database.")
    else:
        month_name, event = result
        print(f"\nHello, {name}!")
        print(f"Month {month_number}: {month_name}")
        print(f"Event: {event}")


if __name__ == "__main__":
    main()
