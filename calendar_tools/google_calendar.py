from datetime import datetime
from utils.auth import get_calendar_service

def create_event(summary, start_time, end_time):
    service = get_calendar_service()

    event = {
        'summary': summary,
        'start': {
            'dateTime': start_time + ":00",
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': end_time + ":00",
            'timeZone': 'Asia/Kolkata',
        }
    }

    return service.events().insert(
        calendarId='primary',
        body=event
    ).execute()


def list_events():
    service = get_calendar_service()
    now = datetime.utcnow().isoformat() + 'Z'

    events_result = service.events().list(
        calendarId='primary',
        timeMin=now,
        maxResults=10,
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    clean_events = []
    for event in events:
        start = event['start'].get('dateTime')
        if start:  # ignore all-day events like birthdays
            clean_events.append({
                "summary": event.get("summary", "No Title"),
                "start": start
            })

    return clean_events
