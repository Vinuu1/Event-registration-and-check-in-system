"""
main.py
Entry point for the Event Registration and Check-in System.
Handles the CLI menu and user interaction.
"""

from services import EventService, RegistrationService

def main():
    event_service = EventService()
    registration_service = RegistrationService()

    while True:
        print("\n--- Event Registration and Check-in System ---")
        print("1. Create Event")
        print("2. List Events")
        print("3. Register Attendee")
        print("4. Check-in Attendee")
        print("5. List Registrations")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            name = input("Enter event name: ")
            date = input("Enter event date (YYYY-MM-DD): ")
            try:
                total_seats = int(input("Enter total seats: "))
                result = event_service.create_event(name, date, total_seats)
                print(result)
            except ValueError:
                print("Invalid input for seats. Please enter a number.")

        elif choice == '2':
            events = event_service.list_events()
            if not events:
                print("No events found.")
            else:
                for event in events:
                    print(event)

        elif choice == '3':
            event_id = input("Enter event ID: ")
            name = input("Enter attendee name: ")
            email = input("Enter attendee email: ")
            result = registration_service.register_attendee(event_id, name, email)
            print(result)

        elif choice == '4':
            registration_id = input("Enter registration ID: ")
            result = registration_service.check_in(registration_id)
            print(result)

        elif choice == '5':
            event_id = input("Enter event ID: ")
            registrations = registration_service.list_registrations(event_id)
            if not registrations:
                print("No registrations found for this event.")
            else:
                for reg in registrations:
                    print(reg)

        elif choice == '6':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()
