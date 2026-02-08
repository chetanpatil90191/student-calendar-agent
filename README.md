🎓 Academic Scheduling Assistant (AI-Powered)

An AI-powered academic scheduling assistant designed to help students efficiently manage their academic schedules, assignments, and deadlines using natural language commands and Google Calendar integration.

This project focuses on core calendar management fundamentals, practical scheduling logic, and a clean Streamlit-based user interface suitable for academic submission and industry demonstration.
--------------------------------------------------------------------------------------------------------------------------------------------------
🚀 Features

📅 Smart Event Scheduling

Schedule academic events using natural language commands

Example: Schedule AI lecture on 2026-02-10 from 10 am to 11 am
Events are automatically added to Google Calendar

⚠️ Conflict Detection

Detects overlapping events before scheduling

Warns the user if a conflict exists

🗑️ Event Deletion

Delete scheduled events using simple commands

Example:Delete AI lecture
--------------------------------------------------------------------------------------------------------------------------------------------------
📌 Assignment Tracker

Add assignments with:

Title

Due date

Priority (Low / Medium / High)

View upcoming assignments in one place
--------------------------------------------------------------------------------------------------------------------------------------------------
📋 Upcoming Events View

Clean list-based view of all upcoming calendar events

Normalized and readable time format (no raw ISO timestamps)
--------------------------------------------------------------------------------------------------------------------------------------------------
📤 Export Schedule

Export events and assignments as a file for reporting or submission
--------------------------------------------------------------------------------------------------------------------------------------------------
🧠 What This Project Demonstrates

Calendar API integration (Google Calendar)

Natural Language Processing for scheduling

Conflict detection logic

Practical Streamlit application development

Real-world academic time management use case
--------------------------------------------------------------------------------------------------------------------------------------------------
🛠️ Tech Stack:

| Component    | Technology                            |
| ------------ | ------------------------------------- |
| Frontend     | Streamlit                             |
| Backend      | Python                                |
| Calendar API | Google Calendar API                   |
| NLP          | Rule-based parsing (LLM-ready design) |
| Database     | SQLite (assignments & metadata)       |
| Deployment   | Streamlit Cloud (optional)            |



📂 Project Structure

student-calendar-agent/
│
├── app.py                    # Streamlit application
├── requirements.txt          # Dependencies
├── README.md                 # Project documentation
├── assignments.db            # SQLite database
│
├── calendar_tools/
│   ├── google_calendar.py    # Google Calendar API logic
│
├── utils/
│   ├── parser.py             # Natural language command parsing
│   ├── conflict.py           # Conflict detection logic



