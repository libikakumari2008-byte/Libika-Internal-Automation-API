
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Internal Automation API",
    description="API for managing internal workflows",
    version="1.0.0"
)

tasks = []
team_updates = []
employee_records = []

class Task(BaseModel):
    employee_name: str
    task_name: str
    status: str = "Pending"

class TeamUpdate(BaseModel):
    message: str

class Employee(BaseModel):
    name: str
    department: str
    role: str

@app.get("/")
def home():
    return {
        "message": "Internal Automation API",
        "status": "Running Successfully"
    }

@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task.model_dump())
    return {"message": "Task added successfully", "task": task}

@app.get("/tasks")
def view_tasks():
    return {"total_tasks": len(tasks), "tasks": tasks}

@app.post("/team-updates")
def add_update(update: TeamUpdate):
    team_updates.append(update.message)
    return {"message": "Team update added successfully"}

@app.get("/team-updates")
def view_updates():
    return {"updates": team_updates}

@app.post("/employees")
def add_employee(employee: Employee):
    employee_records.append(employee.model_dump())
    return {"message": "Employee record added successfully"}

@app.get("/employees")
def view_employees():
    return {
        "total_employees": len(employee_records),
        "employees": employee_records
    }

@app.get("/reports/summary")
def generate_summary():
    return {
        "total_tasks": len(tasks),
        "total_team_updates": len(team_updates),
        "total_employees": len(employee_records)
    }
