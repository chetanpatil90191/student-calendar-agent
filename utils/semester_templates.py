SEMESTER_TEMPLATES = {
    "Semester 1": [
        ("Maths Lecture", "09:00", "10:00"),
        ("Physics Lab", "11:00", "13:00"),
        ("CS Tutorial", "14:00", "15:00"),
    ],
    "Semester 2": [
        ("AI Lecture", "10:00", "11:00"),
        ("ML Lab", "12:00", "14:00"),
        ("Maths Tutorial", "15:00", "16:00"),
    ],
}


def get_semester_template(name):
    return SEMESTER_TEMPLATES.get(name, [])
