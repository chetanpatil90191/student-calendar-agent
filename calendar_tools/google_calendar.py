from datetime import datetime
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")

def create_event(service, title, start, end, description=""):
    event = {
        "summary": title,
        "description": description,
        "start": {
            "dateTime": start,
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end,
            "timeZone": "Asia/Kolkata",
        },
    }
    service.events().insert(calendarId="primary", body=event).execute()


def list_events(service, max_results=50):
    now = datetime.now(tz=IST).isoformat()

    result = service.events().list(
        calendarId="primary",
        timeMin=now,
        maxResults=max_results,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = []
    for e in result.get("items", []):
        start = e["start"].get("dateTime")
        end = e["end"].get("dateTime")

        if not start or not end:
            continue

        events.append({
            "id": e["id"],
            "title": e.get("summary", "No Title"),
            "start": start,
            "end": end,
            "description": e.get("description", "")
        })

    return events


def delete_event(service, event_id):
    service.events().delete(calendarId="primary", eventId=event_id).execute()
