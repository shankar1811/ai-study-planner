from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from datetime import date

app = FastAPI()

templates = Jinja2Templates(directory="templates")


# ---------------- HOME ROUTE ----------------

@app.get("/")
def home():
    return {"message": "AI Study Planner Running 🚀"}


# ---------------- PLANNER PAGE ----------------

@app.get("/planner", response_class=HTMLResponse)
def planner_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# ---------------- MULTI SUBJECT STUDY PLAN ----------------

@app.post("/generate-plan-form", response_class=HTMLResponse)
def generate_plan_form(

    request: Request,

    subject1: str = Form(...),
    difficulty1: int = Form(...),
    weakness1: int = Form(...),

    subject2: str = Form(None),
    difficulty2: int = Form(None),
    weakness2: int = Form(None),

    subject3: str = Form(None),
    difficulty3: int = Form(None),
    weakness3: int = Form(None),

    exam_date: date = Form(...),
    hours_per_day: int = Form(...)
):

    today = date.today()
    days_remaining = (exam_date - today).days

    if days_remaining <= 0:
        return HTMLResponse("<h2>Exam date must be in the future</h2>")


    # -------- SUBJECT PRIORITY --------

    subjects = []

    subjects.append({
        "name": subject1,
        "priority": difficulty1 * weakness1
    })

    if subject2:
        subjects.append({
            "name": subject2,
            "priority": difficulty2 * weakness2
        })

    if subject3:
        subjects.append({
            "name": subject3,
            "priority": difficulty3 * weakness3
        })


    total_priority = sum(s["priority"] for s in subjects)


    # -------- STUDY SCHEDULE --------

    schedule_html = """
    <h2>Study Schedule</h2>
    <table border="1" style="border-collapse: collapse; width:70%;">
    <tr>
        <th>Day</th>
        <th>Study Plan</th>
    </tr>
    """


    for day in range(1, days_remaining + 1):

        day_plan = ""

        for subject in subjects:

            allocated_hours = (subject["priority"] / total_priority) * hours_per_day

            day_plan += f"{subject['name']} {round(allocated_hours,1)}h, "

        schedule_html += f"""
        <tr>
            <td>{day}</td>
            <td>{day_plan}</td>
        </tr>
        """


    schedule_html += "</table>"


    # -------- RESULT PAGE --------

    result_html = f"""
    <h1>AI Study Plan Result</h1>

    <p><b>Days Remaining:</b> {days_remaining}</p>
    <p><b>Daily Study Hours:</b> {hours_per_day}</p>

    {schedule_html}

    <br><br>
    <a href="/planner">Go Back</a>
    """


    return HTMLResponse(result_html)