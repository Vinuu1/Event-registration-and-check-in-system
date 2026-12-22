# Event Registration and Check-in System

A Python and SQLite-based application designed to simplify event management, participant registration, and attendance tracking.

## Project Overview

The Event Registration and Check-in System helps colleges and organisations manage events efficiently. It maintains participant records, handles registrations, prevents duplicate entries, and ensures that event seat limits are not exceeded.

## Features

- Create and manage events.
- Register participants for events.
- Prevent duplicate registrations.
- Automatically prevent overbooking.
- Manage participant information.
- Check-in registered participants.
- Track event attendance.
- Store data using SQLite.

## Technologies Used

- **Programming Language:** Python
- **Database:** SQLite
- **Concepts:** Object-Oriented Programming (OOP)
- **Architecture:** Three-Layer Architecture

## Project Structure

```text
Event-registration-and-check-in-system/
│
├── main.py
├── database/
├── models/
├── services/
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Vinuu1/Event-registration-and-check-in-system.git
```

### 2. Navigate to Project Folder

```bash
cd Event-registration-and-check-in-system
```

### 3. Run the Application

```bash
python main.py
```

## How It Works

1. The organiser creates an event with a limited number of seats.
2. Participants register for available events.
3. The system checks for duplicate registrations.
4. Seat availability is verified before registration.
5. Registered participants are checked in during the event.
6. Attendance records are maintained in the database.

## Architecture

The project follows a Three-Layer Architecture:

1. **Presentation Layer:** Handles user interaction.
2. **Business Logic Layer:** Handles registration, validation, and check-in operations.
3. **Data Access Layer:** Manages SQLite database operations.

## Team Members





## License

This project is developed for educational purposes as part of an academic project.
