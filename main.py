from pyscript import document

subjects = ['Science', 'Math', 'English', 'Filipino', 'PE', 'ICT']
units = (3, 3, 3, 3, 2, 3)

def calculate_gwa(*args, **kwargs):
    first_name = document.querySelector("#first_name").value.strip()
    last_name = document.querySelector("#last_name").value.strip()

    ids = ['science', 'math', 'english', 'filipino', 'pe', 'ict']
    grades = []
    try:
        for subject in ids:
            value = document.querySelector(f"#{subject}").value
            grades.append(float(value))
    except Exception:
        document.querySelector("#result").innerHTML = (
            "<div class='alert alert-danger'>Please enter valid numeric grades for all subjects.</div>"
        )
        return

    total_units = sum(units)
    weighted_sum = sum(g * u for g, u in zip(grades, units))
    gwa = weighted_sum / total_units if total_units else 0

    result = "<div class='card p-3'>"
    result += "<h4>Student Information</h4>"
    result += f"<p>Name: {first_name} {last_name}</p>"
    result += "<h4>Grade Summary</h4><ul class='list-unstyled'>"
    for subject, grade in zip(subjects, grades):
        result += f"<li>{subject}: {grade}</li>"
    result += f"</ul><h4>General Weighted Average: {gwa:.2f}</h4></div>"

    document.querySelector("#result").innerHTML = result