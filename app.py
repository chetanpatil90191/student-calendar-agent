import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
import re
import pandas as pd

from utils.auth import get_calendar_service
from calendar_tools.google_calendar import (
    create_event,
    list_events,
    delete_event
)

IST = ZoneInfo("Asia/Kolkata")

st.set_page_config("Academic Scheduling Application", layout="wide")
st.title("🎓 Academic Scheduling Application")

service = get_calendar_service()

# ------------------ HELPERS ------------------

def parse_command(text):
    """
    Expected format:
    Schedule <title> on YYYY-MM-DD from 10 am to 11 am
    """
    pattern = r"schedule (.+) on (\d{4}-\d{2}-\d{2}) from (\d{1,2}) (am|pm) to (\d{1,2}) (am|pm)"
    match = re.search(pattern, text.lower())

    if not match:
        return None

    title = match.group(1).title()
    date = match.group(2)

    sh, sm = int(match.group(3)), match.group(4)
    eh, em = int(match.group(5)), match.group(6)

    if sm == "pm" and sh != 12:
        sh += 12
    if sm == "am" and sh == 12:
        sh = 0
    if em == "pm" and eh != 12:
        eh += 12
    if em == "am" and eh == 12:
        eh = 0

    start = datetime.fromisoformat(f"{date}T{sh:02d}:00").replace(tzinfo=IST)
    end = datetime.fromisoformat(f"{date}T{eh:02d}:00").replace(tzinfo=IST)

    return title, start, end


def has_conflict(start, end, events):
    for e in events:
        es = datetime.fromisoformat(e["start"]).astimezone(IST)
        ee = datetime.fromisoformat(e["end"]).astimezone(IST)
        if start < ee and end > es:
            return True, e["title"]
    return False, None


# ------------------ TABS ------------------

tab1, tab2, tab3, tab4 = st.tabs([
    "➕ Schedule Event",
    "📋 View Events",
    "📌 Assignments",
    "⬇️ Export"
])

# ------------------ TAB 1: ADD EVENT ------------------

with tab1:
    st.subheader("Schedule Event (Natural Language)")

    command = st.text_input(
        "Example: Schedule AI lecture on 2026-02-10 from 10 am to 11 am"
    )

    if st.button("Schedule Event"):
        parsed = parse_command(command)

        if not parsed:
            st.error("Invalid format. Follow the example exactly.")
        else:
            title, start, end = parsed
            events = list_events(service)

            conflict, cname = has_conflict(start, end, events)
            if conflict:
                st.error(f"Time conflict with existing event: {cname}")
            else:
                create_event(
                    service,
                    title,
                    start.isoformat(),
                    end.isoformat()
                )
                st.success("Event scheduled successfully!")
                st.rerun()

# ------------------ TAB 2: VIEW EVENTS ------------------

with tab2:
    st.subheader("Upcoming Events")

    events = list_events(service)

    if not events:
        st.info("No upcoming events.")
    else:
        for e in events:
            col1, col2 = st.columns([4, 1])

            start = datetime.fromisoformat(e["start"]).astimezone(IST).strftime(
                "%d %b %Y, %I:%M %p"
            )
            end = datetime.fromisoformat(e["end"]).astimezone(IST).strftime("%I:%M %p")

            col1.write(
                f"**{e['title']}**  \n"
                f"{start} – {end}"
            )

            if col2.button("❌ Delete", key=e["id"]):
                delete_event(service, e["id"])
                st.success("Event deleted.")
                st.rerun()

# ------------------ TAB 3: ASSIGNMENTS ------------------

with tab3:
    st.subheader("Assignment Tracker")

    if "assignments" not in st.session_state:
        st.session_state.assignments = []

    with st.form("assignment_form"):
        name = st.text_input("Assignment Name")
        due = st.date_input("Due Date")
        priority = st.selectbox("Priority", ["High", "Medium", "Low"])
        submit = st.form_submit_button("Add Assignment")

        if submit:
            st.session_state.assignments.append({
                "name": name,
                "due": due,
                "priority": priority
            })
            st.success("Assignment added!")

    for a in st.session_state.assignments:
        st.write(
            f"**{a['name']}** — Due: {a['due']} | Priority: `{a['priority']}`"
        )

# ------------------ TAB 4: EXPORT ------------------

with tab4:
    st.subheader("Export Schedule")

    events = list_events(service)

    if events:
        df = pd.DataFrame(events)
        st.download_button(
            "Export to CSV",
            df.to_csv(index=False),
            file_name="academic_schedule.csv",
            mime="text/csv"
        )
    else:
        st.info("No events to export.")
