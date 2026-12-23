"""
services.py
Core business rules and logic orchestrating the interactions between models and repositories.
"""
from models import Event, Participant, Registration, Checkin

class EventService:
    def __init__(self):
        self.events = {}
        self.next_id = 1

    def create_event(self, name, date, total_seats):
        try:
            event = Event(self.next_id, name, date, total_seats)
            self.events[self.next_id] = event
            self.next_id += 1
            return f"Event created successfully with ID {event.id}."
        except ValueError as e:
            return f"Error: {str(e)}"

    def list_events(self):
        return list(self.events.values())

    def get_event(self, event_id):
        return self.events.get(event_id)

    def update_event(self, event_id, name=None, date=None, total_seats=None):
        event = self.get_event(event_id)
        if not event:
            return "Error: Event not found."

        try:
            if name:
                if not name.strip(): raise ValueError("Name cannot be empty.")
                event.name = name
            if date:
                event.date = date
            if total_seats is not None:
                if total_seats <= 0: raise ValueError("Seats must be positive.")
                event.total_seats = total_seats
            return f"Event {event_id} updated successfully."
        except ValueError as e:
            return f"Error: {str(e)}"

    def delete_event(self, event_id):
        if event_id in self.events:
            del self.events[event_id]
            return f"Event {event_id} deleted successfully."
        return "Error: Event not found."

    def check_capacity(self, event_id, current_registrations_count):
        event = self.get_event(event_id)
        if not event:
            return "Error: Event not found."
        available = event.total_seats - current_registrations_count
        return f"Capacity: {current_registrations_count}/{event.total_seats} (Available: {available})"

class RegistrationService:
    def __init__(self):
        self.registrations = {}
        self.participants = {}
        self.checkins = {}
        self.reg_next_id = 1
        self.part_next_id = 1
        self.checkin_next_id = 1

    def register_attendee(self, event_id, attendee_name, attendee_email, event_service):
        event = event_service.get_event(event_id)
        if not event:
            return "Error: Event not found."

        # Check capacity
        current_count = self.get_registration_count(event_id)
        if current_count >= event.total_seats:
            return "Error: Event is at full capacity."

        try:
            participant = Participant(self.part_next_id, attendee_name, attendee_email)
            self.participants[self.part_next_id] = participant

            registration = Registration(self.reg_next_id, event_id, self.part_next_id)
            self.registrations[self.reg_next_id] = registration

            self.part_next_id += 1
            self.reg_next_id += 1
            return f"Registered successfully. Registration ID: {registration.id}"
        except ValueError as e:
            return f"Error: {str(e)}"

    def check_in(self, registration_id):
        if registration_id not in self.registrations:
            return "Error: Registration ID not found."

        # Check if already checked in
        for c in self.checkins.values():
            if c.registration_id == registration_id:
                return "Error: Already checked in."

        checkin = Checkin(self.checkin_next_id, registration_id)
        self.checkins[self.checkin_next_id] = checkin
        self.checkin_next_id += 1
        return f"Check-in successful. Check-in ID: {checkin.id}"

    def list_registrations(self, event_id):
        return [r for r in self.registrations.values() if r.event_id == event_id]

    def get_registration_count(self, event_id):
        return len(self.list_registrations(event_id))

    def get_participant(self, participant_id):
        return self.participants.get(participant_id)