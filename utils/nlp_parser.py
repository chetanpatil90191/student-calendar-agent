import re


def parse_schedule_command(command):
    pattern = (
        r"(add|schedule) (lecture|lab|tutorial)?\s*(.+?) "
        r"on (\d{4}-\d{2}-\d{2}) from (\d{1,2}) to (\d{1,2})"
    )

    match = re.search(pattern, command.lower())
    if not match:
        return None

    course_type = match.group(2) or "class"
    title = f"{match.group(3).title()} ({course_type.title()})"
    date = match.group(4)

    start = f"{date}T{match.group(5).zfill(2)}:00"
    end = f"{date}T{match.group(6).zfill(2)}:00"

    return title, start, end
