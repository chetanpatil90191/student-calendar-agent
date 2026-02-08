from datetime import datetime

INDIAN_ACADEMIC_EVENTS = [
    ("Republic Day", "2026-01-26"),
    ("Holi", "2026-03-14"),
    ("Independence Day", "2026-08-15"),
    ("Diwali", "2026-11-08"),
]

SEMESTER_BREAKS = [
    ("Winter Break", "2026-12-15", "2026-12-31"),
    ("Summer Break", "2026-05-15", "2026-06-30"),
]


def get_indian_academic_events():
    return INDIAN_ACADEMIC_EVENTS


def is_semester_break(date_str):
    date = datetime.fromisoformat(date_str)
    for _, start, end in SEMESTER_BREAKS:
        if datetime.fromisoformat(start) <= date <= datetime.fromisoformat(end):
            return True
    return False
