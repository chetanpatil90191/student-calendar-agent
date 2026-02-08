from datetime import datetime


def export_events_to_txt(events):
    filename = "schedule.txt"

    with open(filename, "w") as f:
        f.write("Academic Schedule\n")
        f.write("=================\n\n")

        for e in events:
            f.write(f"{e['summary']} - {e['start']}\n")

    return filename
