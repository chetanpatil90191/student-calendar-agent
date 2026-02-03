import streamlit as st
from calendar_tools.google_calendar import create_event, list_events

st.set_page_config(page_title="Student Calendar Assistant")
st.title("🎓 Student Calendar Assistant")

# ---------------- ADD CLASS ----------------
st.subheader("Add Class")

title = st.text_input("Class Name")

start = st.text_input(
    "Start Time (YYYY-MM-DDTHH:MM)  e.g. 2026-02-06T09:00"
)

end = st.text_input(
    "End Time (YYYY-MM-DDTHH:MM)  e.g. 2026-02-06T10:00"
)

if st.button("Add to Calendar"):
    if not title or not start or not end:
        st.error("Please fill all fields")
    else:
        try:
            create_event(title, start, end)
            st.success("✅ Class added to Google Calendar!")
        except Exception as e:
            st.error(f"❌ Error adding event: {e}")

# ---------------- UPCOMING EVENTS ----------------
st.subheader("Upcoming Events")

events = list_events()

if not events:
    st.write("No upcoming classes.")
else:
    for event in events:
        st.write(f"📌 {event['summary']} — {event['start']}")
