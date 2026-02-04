import streamlit as st
from calendar_tools.google_calendar import (
    create_event,
    list_events,
    check_time_conflict,
    find_free_time_tomorrow
)
from utils.nlp_parser import parse_schedule_command

st.set_page_config(page_title="Student Calendar Agent")
st.title("🎓 AI Student Calendar Agent")

# ---------------- NLP SCHEDULING ----------------
st.subheader("🗣️ Natural Language Scheduling")

cmd = st.text_input(
    "Example: Add AI class on 2026-02-10 from 10 to 11"
)

if st.button("Schedule"):
    parsed = parse_schedule_command(cmd)

    if not parsed:
        st.error("Could not understand command.")
    else:
        title, start, end = parsed
        if check_time_conflict(start, end):
            st.warning("⚠️ Time conflict detected")
        else:
            create_event(title, start, end)
            st.success("Event scheduled successfully")

# ---------------- ASSIGNMENT TRACKING ----------------
st.divider()
st.subheader("📚 Add Assignment Deadline")

assignment = st.text_input("Assignment Name")
due = st.text_input("Due Date (YYYY-MM-DDTHH:MM)")

if st.button("Add Assignment"):
    create_event(
        f"Assignment: {assignment}",
        due,
        due
    )
    st.success("Assignment added with reminder")

# ---------------- FREE TIME QUERY ----------------
st.divider()
st.subheader("🕒 Scheduling Queries")

if st.button("Find free time tomorrow"):
    st.info(find_free_time_tomorrow())

# ---------------- UPCOMING EVENTS ----------------
st.divider()
st.subheader("📅 Upcoming Events")

for e in list_events():
    st.write(f"• {e['summary']} — {e['start']}")
