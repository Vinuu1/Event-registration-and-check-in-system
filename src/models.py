"""
models.py
Domain objects representing events, participants, registrations, and check-ins.
"""
import re
from datetime import datetime

class Event:
    def __init__(self, event_id, name, date, total_seats):
        if not name or len(name.strip()) == 0:
            raise ValueError("Event name cannot be empty.")
        if total_seats <= 0:
            raise ValueError("Total seats must be a positive integer.")

        self.id = event_id
        self.name = name
        self.date = date
        self.total_seats = total_seats

    def __str__(self):
        return f"Event(ID: {self.id}, Name: {self.name}, Date: {self.date}, Seats: {self.total_seats})"

class Participant:
    def __init__(self, participant_id, name, email):
        if not name or len(name.strip()) == 0:
            raise ValueError("Participant name cannot be empty.")
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            raise ValueError("Invalid email format.")

        self.id = participant_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"Participant(ID: {self.id}, Name: {self.name}, Email: {self.email})"

class Registration:
    def __init__(self, registration_id, event_id, participant_id):
        self.id = registration_id
        self.event_id = event_id
        self.participant_id = participant_id
        self.registration_date = datetime.now()

    def __str__(self):
        return f"Registration(ID: {self.id}, Event ID: {self.event_id}, Participant ID: {self.participant_id})"

class Checkin:
    def __init__(self, checkin_id, registration_id):
        self.id = checkin_id
        self.registration_id = registration_id
        self.checkin_time = datetime.now()

    def __str__(self):
        return f"Checkin(ID: {self.id}, Registration ID: {self.registration_id}, Time: {self.checkin_time})"