# ============================================================
#        Booking Management System (BMS)
#        Smart City - Car Licensing Service
# ============================================================

# ─── DATA STRUCTURE ─────────────────────────────────────────

services = {
    1: {
        "name": "New Car ID",
        "schedule": [
            {"date": "01/06/2025", "day": "Sunday",    "slots": {"9:00 AM": 3, "10:00 AM": 7, "11:00 AM": 10, "12:00 PM": 5, "1:00 PM": 2}},
            {"date": "02/06/2025", "day": "Monday",    "slots": {"9:00 AM": 8, "10:00 AM": 6, "11:00 AM": 4,  "12:00 PM": 9, "1:00 PM": 1}},
            {"date": "03/06/2025", "day": "Tuesday",   "slots": {"9:00 AM": 2, "10:00 AM": 2, "11:00 AM": 3,  "12:00 PM": 1, "1:00 PM": 0}},
            {"date": "04/06/2025", "day": "Wednesday", "slots": {"9:00 AM": 9, "10:00 AM": 8, "11:00 AM": 7,  "12:00 PM": 6, "1:00 PM": 5}},
            {"date": "05/06/2025", "day": "Thursday",  "slots": {"9:00 AM": 4, "10:00 AM": 5, "11:00 AM": 6,  "12:00 PM": 7, "1:00 PM": 8}},
        ]
    },
    2: {
        "name": "Renew Car ID",
        "schedule": [
            {"date": "01/06/2025", "day": "Sunday",    "slots": {"9:00 AM": 0, "10:00 AM": 3, "11:00 AM": 5,  "12:00 PM": 2, "1:00 PM": 4}},
            {"date": "02/06/2025", "day": "Monday",    "slots": {"9:00 AM": 6, "10:00 AM": 7, "11:00 AM": 8,  "12:00 PM": 9, "1:00 PM": 10}},
            {"date": "03/06/2025", "day": "Tuesday",   "slots": {"9:00 AM": 1, "10:00 AM": 0, "11:00 AM": 2,  "12:00 PM": 3, "1:00 PM": 1}},
            {"date": "04/06/2025", "day": "Wednesday", "slots": {"9:00 AM": 5, "10:00 AM": 4, "11:00 AM": 6,  "12:00 PM": 5, "1:00 PM": 7}},
            {"date": "05/06/2025", "day": "Thursday",  "slots": {"9:00 AM": 3, "10:00 AM": 2, "11:00 AM": 4,  "12:00 PM": 6, "1:00 PM": 5}},
        ]
    },
    3: {
        "name": "New Driving License",
        "schedule": [
            {"date": "01/06/2025", "day": "Sunday",    "slots": {"9:00 AM": 7, "10:00 AM": 8, "11:00 AM": 9,  "12:00 PM": 6, "1:00 PM": 5}},
            {"date": "02/06/2025", "day": "Monday",    "slots": {"9:00 AM": 2, "10:00 AM": 1, "11:00 AM": 0,  "12:00 PM": 3, "1:00 PM": 4}},
            {"date": "03/06/2025", "day": "Tuesday",   "slots": {"9:00 AM": 10,"10:00 AM": 9, "11:00 AM": 8,  "12:00 PM": 7, "1:00 PM": 6}},
            {"date": "04/06/2025", "day": "Wednesday", "slots": {"9:00 AM": 1, "10:00 AM": 2, "11:00 AM": 3,  "12:00 PM": 4, "1:00 PM": 5}},
            {"date": "05/06/2025", "day": "Thursday",  "slots": {"9:00 AM": 6, "10:00 AM": 5, "11:00 AM": 4,  "12:00 PM": 3, "1:00 PM": 2}},
        ]
    },
    4: {
        "name": "Renew Driving License",
        "schedule": [
            {"date": "01/06/2025", "day": "Sunday",    "slots": {"9:00 AM": 4, "10:00 AM": 3, "11:00 AM": 2,  "12:00 PM": 1, "1:00 PM": 0}},
            {"date": "02/06/2025", "day": "Monday",    "slots": {"9:00 AM": 9, "10:00 AM": 8, "11:00 AM": 7,  "12:00 PM": 6, "1:00 PM": 5}},
            {"date": "03/06/2025", "day": "Tuesday",   "slots": {"9:00 AM": 3, "10:00 AM": 4, "11:00 AM": 5,  "12:00 PM": 6, "1:00 PM": 7}},
            {"date": "04/06/2025", "day": "Wednesday", "slots": {"9:00 AM": 0, "10:00 AM": 1, "11:00 AM": 2,  "12:00 PM": 3, "1:00 PM": 4}},
            {"date": "05/06/2025", "day": "Thursday",  "slots": {"9:00 AM": 8, "10:00 AM": 9, "11:00 AM": 10, "12:00 PM": 7, "1:00 PM": 6}},
        ]
    },
    5: {
        "name": "Lost ID",
        "schedule": [
            {"date": "01/06/2025", "day": "Sunday",    "slots": {"9:00 AM": 1, "10:00 AM": 2, "11:00 AM": 3,  "12:00 PM": 4, "1:00 PM": 5}},
            {"date": "02/06/2025", "day": "Monday",    "slots": {"9:00 AM": 6, "10:00 AM": 5, "11:00 AM": 4,  "12:00 PM": 3, "1:00 PM": 2}},
            {"date": "03/06/2025", "day": "Tuesday",   "slots": {"9:00 AM": 8, "10:00 AM": 7, "11:00 AM": 6,  "12:00 PM": 5, "1:00 PM": 4}},
            {"date": "04/06/2025", "day": "Wednesday", "slots": {"9:00 AM": 2, "10:00 AM": 3, "11:00 AM": 4,  "12:00 PM": 5, "1:00 PM": 6}},
            {"date": "05/06/2025", "day": "Thursday",  "slots": {"9:00 AM": 9, "10:00 AM": 8, "11:00 AM": 7,  "12:00 PM": 6, "1:00 PM": 5}},
        ]
    },
}

MAX_SLOTS = 10

# ─── USER STORAGE ───────────────────────────────────────────

users = {}  # {username: password}

# ─── DATA SCIENCE FUNCTIONS ─────────────────────────────────

def calculate_mean(service):
    """Calculate the mean of all reservations across all days and slots."""
    all_values = []
    for day_data in service["schedule"]:
        for bookings in day_data["slots"].values():
            all_values.append(bookings)
    return sum(all_values) / len(all_values)


def most_crowded_day(service):
    """Return the day with the highest total bookings."""
    day_totals = {}
    for day_data in service["schedule"]:
        total = sum(day_data["slots"].values())
        day_totals[day_data["day"]] = total
    return max(day_totals, key=day_totals.get)


def least_crowded_day(service):
    """Return the day with the lowest total bookings."""
    day_totals = {}
    for day_data in service["schedule"]:
        total = sum(day_data["slots"].values())
        day_totals[day_data["day"]] = total
    return min(day_totals, key=day_totals.get)


# ─── PASSWORD VALIDATION ────────────────────────────────────

def is_strong_password(password):
    """Check password: exactly 8 chars, only letters, has upper and lower."""
    if len(password) != 8:
        return False
    if not password.isalpha():
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    return has_upper and has_lower


# ─── DISPLAY HELPERS ────────────────────────────────────────

def print_separator():
    print("-" * 50)


def print_header(title):
    print("\n" + "=" * 50)
    print(f"   {title}")
    print("=" * 50)


# ─── REGISTRATION ───────────────────────────────────────────

def register():
    print_header("Sign Up")
    username = input("Enter a username: ").strip()

    if username in users:
        print("Username already exists. Please try a different one.")
        return

    print("\nPassword Requirements: The password should be 8 characters")
    print("with a mix of Upper and Lower cases (letters only, no numbers or symbols).")

    while True:
        password = input("Enter a password: ").strip()
        if not is_strong_password(password):
            print("Weak password, please try again.")
            continue

        confirm = input("Confirm your password: ").strip()
        if confirm != password:
            print("Passwords mismatched, please try again.")
            continue

        break

    users[username] = password
    print(f"\n✅ Successful Registration! Welcome, {username}.")


# ─── LOGIN ──────────────────────────────────────────────────

def login():
    print_header("Login")
    print("Please log in.")

    while True:
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        if username in users and users[username] == password:
            print(f"\n✅ Welcome, {username}!")
            return username
        else:
            print("❌ Incorrect username or password. Please try again.")


# ─── BOOKING SYSTEM ─────────────────────────────────────────

def booking_system(username):
    print_header("Booking Management System")

    # Display services
    print("Available Services:")
    print_separator()
    for num, service in services.items():
        print(f"  [{num}] {service['name']}")
    print_separator()

    while True:
        try:
            service_choice = int(input("Select a service (1-5): "))
            if service_choice in services:
                break
            else:
                print("Invalid choice. Please select a number between 1 and 5.")
        except ValueError:
            print("Please enter a valid number.")

    selected_service = services[service_choice]
    print(f"\n✅ You selected: {selected_service['name']}")

    # Display days
    print("\nAvailable Days:")
    print_separator()
    for i, day_data in enumerate(selected_service["schedule"], 1):
        print(f"  [{i}] {day_data['day']} - {day_data['date']}")
    print_separator()

    while True:
        try:
            day_choice = int(input("Select a day (1-5): "))
            if 1 <= day_choice <= 5:
                break
            else:
                print("Invalid choice. Please select a number between 1 and 5.")
        except ValueError:
            print("Please enter a valid number.")

    selected_day = selected_service["schedule"][day_choice - 1]
    print(f"\n✅ You selected: {selected_day['day']} ({selected_day['date']})")

    # Display available slots
    print("\nAvailable Time Slots:")
    print_separator()
    available_slots = {}
    slot_index = 1
    for time, bookings in selected_day["slots"].items():
        remaining = MAX_SLOTS - bookings
        if remaining > 0:
            print(f"  [{slot_index}] {time} — {remaining} spots remaining")
            available_slots[slot_index] = time
            slot_index += 1

    if not available_slots:
        print("There are no available slots.")
        return

    print_separator()

    while True:
        try:
            slot_choice = int(input(f"Select a time slot (1-{len(available_slots)}): "))
            if slot_choice in available_slots:
                break
            else:
                print(f"Invalid choice. Please select between 1 and {len(available_slots)}.")
        except ValueError:
            print("Please enter a valid number.")

    selected_slot = available_slots[slot_choice]

    # User details
    print()
    full_name = input("Enter your Full Name: ").strip()
    id_number = input("Enter your ID Number: ").strip()

    # Update bookings count
    selected_day["slots"][selected_slot] += 1

    # Confirmation
    print_header("Booking Confirmation ✅")
    print(f"  Full Name    : {full_name}")
    print(f"  ID Number    : {id_number}")
    print(f"  Service      : {selected_service['name']}")
    print(f"  Date         : {selected_day['date']}")
    print(f"  Day          : {selected_day['day']}")
    print(f"  Time Slot    : {selected_slot}")
    print_separator()
    print("Your reservation has been confirmed. See you there!")


# ─── DATA SCIENCE REPORT ────────────────────────────────────

def show_data_science_report():
    service_1 = services[1]
    print_header("Data Science Report — Service #1: New Car ID")
    mean = calculate_mean(service_1)
    crowded = most_crowded_day(service_1)
    least = least_crowded_day(service_1)
    print(f"  Mean Reservations  : {mean:.2f}")
    print(f"  Most Crowded Day   : {crowded}")
    print(f"  Least Crowded Day  : {least}")
    print_separator()


# ─── MAIN PROGRAM ───────────────────────────────────────────

def main():
    print_header("Welcome to the Smart City BMS")
    print("  Car Licensing & ID Services")

    show_data_science_report()

    while True:
        print("\nWhat would you like to do?")
        print("  [1] Sign Up")
        print("  [2] Login")
        print("  [3] Exit")
        print_separator()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register()
        elif choice == "2":
            if not users:
                print("⚠️  No users registered yet. Please sign up first.")
            else:
                username = login()
                booking_system(username)
        elif choice == "3":
            print("\nGoodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
