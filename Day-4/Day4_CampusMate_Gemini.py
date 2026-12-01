# DriveReady OPC 2026 - Day 4
# CampusMate - Agentic AI Student Assistant
# Concepts: Google Sheets, Pydantic structured output, custom tools,
# agent tool selection, and execution trace analysis.

import os
from datetime import datetime
from typing import Literal, Optional

from google.colab import userdata, auth
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, ToolMessage
from pydantic import BaseModel, Field
import gspread
from google.auth import default

# 1. Gemini API
api_key = userdata.get("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Add GOOGLE_API_KEY in Colab Secrets and enable Notebook access.")
os.environ["GOOGLE_API_KEY"] = api_key

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0.2,
    max_retries=3
)
print("CampusMate AI connected to Gemini!")

# 2. Google Sheets
auth.authenticate_user()
credentials, _ = default()
gc = gspread.authorize(credentials)
SHEET_NAME = "CampusMate Day4 Practice"

try:
    spreadsheet = gc.open(SHEET_NAME)
except gspread.SpreadsheetNotFound:
    spreadsheet = gc.create(SHEET_NAME)

HEADERS = {
    "students": ["student_id", "student_name", "email", "course", "year"],
    "assignments": [
        "assignment_id", "student_id", "subject", "assignment_title",
        "deadline", "priority", "status", "notes", "updated_at"
    ]
}
worksheets = {}
existing = [ws.title for ws in spreadsheet.worksheets()]
for title, headers in HEADERS.items():
    if title in existing:
        ws = spreadsheet.worksheet(title)
        if not ws.get_all_values():
            ws.append_row(headers)
    else:
        ws = spreadsheet.add_worksheet(title=title, rows=1000, cols=len(headers))
        ws.append_row(headers)
    worksheets[title] = ws
print("Connected to:", spreadsheet.url)

# 3. Sample student data for demonstration; replace with real records.
STUDENTS = {
    "S101": {"student_id": "S101", "student_name": "Ananya",
             "email": "ananya@example.com", "course": "AIML", "year": "3"},
    "S102": {"student_id": "S102", "student_name": "Rahul",
             "email": "rahul@example.com", "course": "CSE", "year": "3"},
    "S103": {"student_id": "S103", "student_name": "Sneha",
             "email": "sneha@example.com", "course": "AIML", "year": "3"}
}

# 4. Pydantic structured output
class StudentAssignmentRecord(BaseModel):
    student_id: str = Field(description="Student ID")
    student_name: str = Field(description="Student name")
    subject: str = Field(description="Subject name")
    assignment_title: str = Field(description="Assignment title")
    deadline: Optional[str] = Field(default=None, description="Deadline in YYYY-MM-DD format")
    priority: Literal["Low", "Medium", "High"] = "Medium"
    status: Literal["Pending", "In Progress", "Completed"] = "Pending"
    notes: Optional[str] = None

print("Pydantic StudentAssignmentRecord model ready!")

# 5. CampusMate tools
@tool
def find_student(student_id: str) -> str:
    """Find a student by student ID and return name, email, course, and year.

    Args:
        student_id: Student ID, for example S101.
    """
    student = STUDENTS.get(student_id.strip().upper())
    if not student:
        return "Student not found. Please verify the student ID."
    return str(student)

@tool
def draft_assignment_reminder(
    student_name: str,
    subject: str,
    assignment_title: str,
    deadline: str = "Not provided"
) -> str:
    """Draft a polite reminder for a student about an assignment.

    Args:
        student_name: Student name.
        subject: Assignment subject.
        assignment_title: Assignment title.
        deadline: Confirmed deadline or Not provided.
    """
    return (
        f"Hello {student_name},\\n\\n"
        "This is a friendly reminder from CampusMate.\\n"
        f"Subject: {subject}\\nAssignment: {assignment_title}\\n"
        f"Deadline: {deadline}\\n\\n"
        "Please plan your work and submit on time.\\nCampusMate AI"
    )

@tool
def log_assignment_update(
    assignment_id: str,
    student_id: str,
    subject: str,
    assignment_title: str,
    deadline: str,
    priority: str,
    status: str,
    notes: str = ""
) -> str:
    """Save a confirmed assignment update to the CampusMate Google Sheet.
    Use only verified information and only after the user requests saving.

    Args:
        assignment_id: Unique assignment ID.
        student_id: Existing student ID.
        subject: Subject name.
        assignment_title: Assignment title.
        deadline: Confirmed deadline or Not provided.
        priority: Low, Medium, or High.
        status: Pending, In Progress, or Completed.
        notes: Additional details.
    """
    try:
        sid = student_id.strip().upper()
        if sid not in STUDENTS:
            return "Update not saved: student ID was not found."
        p = priority.strip().title()
        s = status.strip().title()
        if p not in {"Low", "Medium", "High"}:
            return "Priority must be Low, Medium, or High."
        if s not in {"Pending", "In Progress", "Completed"}:
            return "Status must be Pending, In Progress, or Completed."
        worksheets["assignments"].append_row([
            assignment_id, sid, subject, assignment_title, deadline,
            p, s, notes, datetime.now().isoformat(timespec="seconds")
        ])
        return f"Assignment update saved for {STUDENTS[sid]['student_name']}."
    except Exception as error:
        return f"Could not save assignment update: {error}"

print("Tools:", find_student.name, draft_assignment_reminder.name, log_assignment_update.name)

# 6. Extract structured assignment details from student messages
structured_llm = llm.with_structured_output(StudentAssignmentRecord)
student_messages = [
    "I am Ananya, student ID S101. My DBMS normalization assignment is due 2026-12-05. High priority.",
    "Rahul, S102 here. My Python file handling assignment is due 2026-12-08. Medium priority.",
    "Sneha from S103. My AI decision tree assignment is pending. Deadline not announced yet.",
    "Ananya S101 completed the DBMS normalization assignment.",
    "Rahul S102 is working on the Python file handling assignment. Deadline 2026-12-08."
]
structured_records = []
for message in student_messages:
    print("\\nOriginal message:", message)
    try:
        record = structured_llm.invoke(message)
        structured_records.append(record)
        print(record.model_dump())
    except Exception as error:
        print("Could not extract record:", error)

# 7. CampusMate agent
SYSTEM_PROMPT = """
You are CampusMate AI, an intelligent student learning and assignment assistant.
Use find_student to look up student records.
Use draft_assignment_reminder to draft assignment reminders.
Use log_assignment_update to save assignment updates.
Never invent student IDs, names, deadlines, or assignment details.
Ask for missing information. Do not assume an assignment is completed.
Never save an update unless the user explicitly asks.
Ask for confirmation before saving important updates.
Be polite, supportive, and student-friendly.
This is a practice Google Sheet, not a live college database.
"""
tools = [find_student, draft_assignment_reminder, log_assignment_update]
agent = create_agent(model=llm, tools=tools, system_prompt=SYSTEM_PROMPT)
print("CampusMate AI Agent created!")

# 8. Conversation history
history = []
last_result = None

def chat(user_text):
    global history, last_result
    last_result = agent.invoke({
        "messages": history + [{"role": "user", "content": user_text}]
    })
    history = last_result["messages"]
    for message in reversed(history):
        if isinstance(message, AIMessage) and message.content:
            return message.content
    return "I could not generate a response. Please try again."

# 9. Test the agent
print("\\n--- STUDENT SEARCH ---")
print(chat("Find student S101 and show the student's details."))

print("\\n--- ASSIGNMENT REMINDER ---")
print(chat(
    "Draft an assignment reminder for Ananya about DBMS normalization. "
    "The deadline is 2026-12-05."
))

print("\\n--- ASSIGNMENT UPDATE ---")
print(chat(
    "Please save an update for S101: DBMS normalization assignment, "
    "deadline 2026-12-05, high priority, pending. Assignment ID ASG101."
))

# 10. Poorly described tool test, then restore clear tool names
@tool
def tool1(student_id: str) -> str:
    """does stuff"""
    return find_student.invoke({"student_id": student_id})

test_agent = create_agent(
    model=llm,
    tools=[tool1],
    system_prompt="You help find student details. Use the available tool."
)
test_result = test_agent.invoke({
    "messages": [{"role": "user", "content": "Find details for student S101."}]
})
print("\\n--- POORLY DESCRIBED TOOL TEST ---")
for message in test_result["messages"]:
    message.pretty_print()

agent = create_agent(model=llm, tools=tools, system_prompt=SYSTEM_PROMPT)
print("\\nRestored tools:", [item.name for item in tools])

# 11. Execution trace analysis
history = []
answer = chat("Find student S102 and tell me the course and year.")
print("\\nAgent answer:", answer)

for message in last_result["messages"]:
    message.pretty_print()

tool_calls = sum(
    len(getattr(message, "tool_calls", []) or [])
    for message in last_result["messages"]
)
model_calls = sum(
    isinstance(message, AIMessage) for message in last_result["messages"]
)
tool_results = sum(
    isinstance(message, ToolMessage) for message in last_result["messages"]
)
print("\\n===== EXECUTION TRACE =====")
print("Model calls:", model_calls)
print("Tool calls:", tool_calls)
print("Tool results:", tool_results)

# 12. Display saved assignment records
print("\\nCampusMate Google Sheet assignment records:")
for row in worksheets["assignments"].get_all_records():
    print(row)
