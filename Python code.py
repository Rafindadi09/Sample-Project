"""Simple Equipment Booking System.

This version is intentionally designed for clarity and for coursework submission.
It uses:
- a list to store equipment names
- a list of dictionaries to store booking records

Each booking dictionary contains:
- equipment
- student
- date
"""

from datetime import datetime

# Store equipment names in a simple list.
equipment_list = []

# Store each booking as a dictionary inside a list.
bookings = []


def is_valid_date(date_text):
    """Return True if the date matches YYYY-MM-DD, otherwise False."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_equipment():
    """Add a new equipment item to the equipment list."""
    name = input("Enter equipment name: ").strip()

    if name == "":
        print("Invalid name. Please enter a name.")
    elif name in equipment_list:
        print("This equipment already exists.")
    else:
        equipment_list.append(name)
        print("Equipment added successfully.")


def book_equipment():
    """Record a booking using a dictionary and save it in the bookings list."""
    equipment = input("Enter equipment name: ").strip()
    student = input("Enter student name: ").strip()
    date = input("Enter date (YYYY-MM-DD): ").strip()

    if equipment not in equipment_list:
        print("Equipment does not exist.")
        return

    if student == "":
        print("Student name cannot be empty.")
        return

    if not is_valid_date(date):
        print("Invalid date. Use the format YYYY-MM-DD.")
        return

    # Check for double booking on the same date.
    for booking in bookings:
        if booking["equipment"] == equipment and booking["date"] == date:
            print("This equipment is already booked for that date.")
            return

    # Save the booking as a dictionary.
    new_booking = {
        "equipment": equipment,
        "student": student,
        "date": date
    }
    bookings.append(new_booking)
    print("Booking recorded successfully.")


def view_bookings():
    """Display every booking currently stored in the bookings list."""
    if not bookings:
        print("No bookings found.")
        return

    print("\nCurrent booking records:")
    for number, booking in enumerate(bookings, start=1):
        print(
            f"{number}. Equipment: {booking['equipment']} | "
            f"Student: {booking['student']} | "
            f"Date: {booking['date']}"
        )


def search_booking():
    """Search by equipment name or student name."""
    term = input("Enter student or equipment name to search: ").strip().lower()

    if term == "":
        print("Please enter a search term.")
        return

    found = False
    for booking in bookings:
        if term in booking["student"].lower() or term in booking["equipment"].lower():
            print(
                f"Equipment: {booking['equipment']} | "
                f"Student: {booking['student']} | "
                f"Date: {booking['date']}"
            )
            found = True

    if not found:
        print("No results found.")


def main():
    """Main menu for the Equipment Booking System."""
    while True:
        print("\nEquipment Booking System")
        print("1. Add Equipment")
        print("2. Record Booking")
        print("3. View Bookings")
        print("4. Search Booking")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_equipment()
        elif choice == "2":
            book_equipment()
        elif choice == "3":
            view_bookings()
        elif choice == "4":
            search_booking()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
