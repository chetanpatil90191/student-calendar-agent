import re
from datetime import datetime
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0
)


def _normalize_time(time_str: str):
    """
    Converts:
    10 am -> 10:00
    2 pm -> 14:00
    10:30 am -> 10:30
    """
    time_str = time_str.strip().lower()

    try:
        if "am" in time_str or "pm" in time_str:
            return datetime.strptime(time_str, "%I:%M %p").strftime("%H:%M")
    except ValueError:
        try:
            return datetime.strptime(time_str, "%I %p").strftime("%H:%M")
        except ValueError:
            pass

    # Already 24-hour format
    return time_str


def _regex_fallback(command: str):
    """
    Supports:
    Schedule AI lecture on 2026-03-12 from 10 am to 11 am
    Schedule DBMS lab on 2026-03-13 from 2 pm to 4 pm
    """
    pattern = (
        r"schedule\s+(.*?)\s+on\s+(\d{4}-\d{2}-\d{2})\s+from\s+"
        r"([\d: ]+(?:am|pm))\s+to\s+([\d: ]+(?:am|pm))"
    )

    match = re.search(pattern, command.lower())
    if not match:
        return None

    title = match.group(1).title()
    date = match.group(2)

    start_raw = match.group(3)
    end_raw = match.group(4)

    start = f"{date}T{_normalize_time(start_raw)}"
    end = f"{date}T{_normalize_time(end_raw)}"

    return title, start, end


def parse_with_llm(command: str):
    """
    Robust parser:
    1. Try LLM
    2. Regex fallback with AM/PM support
    """

    prompt = f"""
Extract event details from the command below.
Return ONLY in this format:

TITLE | YYYY-MM-DDTHH:MM | YYYY-MM-DDTHH:MM

Command:
{command}
"""

    try:
        response = llm.invoke(prompt)
        text = response.content.strip()

        parts = [p.strip() for p in text.split("|")]
        if len(parts) == 3:
            return parts[0], parts[1], parts[2]
    except Exception:
        pass

    return _regex_fallback(command)
