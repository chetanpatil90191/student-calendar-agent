import re


def parse_schedule_command(command):
    pattern = r"(add|schedule) (.+?) on (\d{4}-\d{2}-\d{2}) from (\d{1,2}) to (\d{1,2})"
    match = re.search(pattern, command.lower())

    if not match:
        return None

    title = match.group(2).title()
    date = match.group(3)
    start = match.group(4).zfill(2)
    end = match.group(5).zfill(2)

    return (
        title,
        f"{date}T{start}:00",
        f"{date}T{end}:00"
    )
