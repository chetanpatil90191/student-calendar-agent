from datetime import datetime, timedelta
from utils.auth import get_calendar_service


def create_event(summary, start_time, end_time, reminder_minutes=30):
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
        },
        'reminders': {
            'useDefault': False,
            'overrides': [
                {'method': 'email', 'minutes': reminder_minutes},
            ],
        },
    }

    service.events().insert(calendarId='primary', body=event).execute()


def list_events():
    service = get_calendar_service()
    now = datetime.utcnow().isoformat() + 'Z'

    events = service.events().list(
        calendarId='primary',
        timeMin=now,
        maxResults=10,
        singleEvents=True,
        orderBy='startTime'
    ).execute().get('items', [])

    clean = []
    for e in events:
        if e['start'].get('dateTime'):
            clean.append({
                'summary': e['summary'],
                'start': e['start']['dateTime']
            })
    return clean


def check_time_conflict(start_time, end_time):
    service = get_calendar_service()

    events = service.events().list(
        calendarId='primary',
        timeMin=start_time + ":00Z",
        timeMax=end_time + ":00Z",
        singleEvents=True
    ).execute().get('items', [])

    return len(events) > 0


def find_free_time_tomorrow():
    service = get_calendar_service()
    tomorrow = datetime.now() + timedelta(days=1)
    start = tomorrow.replace(hour=9, minute=0)
    end = tomorrow.replace(hour=18, minute=0)

    events = service.events().list(
        calendarId='primary',
        timeMin=start.isoformat() + 'Z',
        timeMax=end.isoformat() + 'Z',
        singleEvents=True
    ).execute().get('items', [])

    if not events:
        return "Tomorrow is completely free 🎉"

    return "You have some events tomorrow — please check calendar."
