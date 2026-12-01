# DriveReady OPC 2026 - Day 6
# Project: CampusMate - LangGraph Intent Routing Workflow
# Concepts: Structured intent classification, conditional routing,
# specialized agents, custom tools, and LangGraph StateGraph.

import os
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from google.colab import userdata
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.graph import StateGraph, START, END


# 1. GEMINI API CONFIGURATION
api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key:
    api_key = userdata.get("GOOGLE_API_KEY")

if not api_key:
    raise RuntimeError(
        "Add GOOGLE_API_KEY in Google Colab Secrets and enable Notebook access."
    )

os.environ["GOOGLE_API_KEY"] = api_key

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    temperature=0
)

print("CampusMate Gemini connected successfully!")


# 2. WORKFLOW STATE AND STRUCTURED INTENT CLASSIFIER
class CampusMateState(TypedDict):
    message: str
    intent: str
    reply: str


class CampusMateIntent(BaseModel):
    intent: Literal["search", "coordinate", "other"] = Field(
        description=(
            "search = find or explain student/academic information; "
            "coordinate = draft assignment reminders or record assignment updates; "
            "other = greetings or unrelated messages"
        )
    )


classifier = llm.with_structured_output(CampusMateIntent)


# 3. ILLUSTRATIVE STUDENT DATA
# These are sample records for practice, not real college records.
DEMO_STUDENTS = [
    {
        "student_id": "STU-001",
        "student_name": "Ananya",
        "course": "AIML",
        "year": "3",
        "assignment_status": "DBMS assignment pending"
    },
    {
        "student_id": "STU-002",
        "student_name": "Rahul",
        "course": "CSE",
        "year": "3",
        "assignment_status": "Python assignment in progress"
    },
    {
        "student_id": "STU-003",
        "student_name": "Sneha",
        "course": "AIML",
        "year": "3",
        "assignment_status": "AI assignment completed"
    }
]

assignment_updates = []


# 4. CAMPUSMATE TOOLS
@tool
def search_student(student_id: str) -> str:
    """Search illustrative student records using a student ID.

    Args:
        student_id: Student ID such as STU-001.
    """
    matches = [
        student for student in DEMO_STUDENTS
        if student["student_id"].lower() == student_id.strip().lower()
    ]
    if not matches:
        return "No matching demo student found. Please check the student ID."
    return str(matches)


@tool
def draft_assignment_reminder(
    student_name: str,
    subject: str,
    assignment_title: str,
    deadline: str
) -> str:
    """Draft a polite assignment reminder. This tool does not send messages.

    Args:
        student_name: Student's name.
        subject: Subject name.
        assignment_title: Assignment title.
        deadline: Confirmed deadline supplied by the user.
    """
    if not all([
        student_name.strip(),
        subject.strip(),
        assignment_title.strip(),
        deadline.strip()
    ]):
        return (
            "Please provide the student name, subject, assignment title, "
            "and confirmed deadline."
        )

    return (
        "Draft message (not sent):\n"
        f"Hello {student_name},\n\n"
        f"This is a friendly reminder about your {assignment_title} "
        f"for {subject}.\n"
        f"Please complete it by {deadline}.\n\n"
        "Thank you!\nCampusMate AI"
    )


@tool
def record_assignment_update(student_id: str, update: str) -> str:
    """Record a user-provided assignment update in temporary notebook memory.

    Args:
        student_id: Student ID.
        update: Assignment status or update supplied by the user.
    """
    if not student_id.strip() or not update.strip():
        return "Please provide both student ID and assignment update."

    known_ids = {student["student_id"] for student in DEMO_STUDENTS}
    if student_id.strip().upper() not in known_ids:
        return "Update not recorded: student ID was not found in demo records."

    item = {
        "student_id": student_id.strip().upper(),
        "update": update.strip()
    }
    assignment_updates.append(item)
    return f"Demo assignment update recorded in temporary memory: {item}"


# 5. SPECIALIZED AGENT PROMPTS
SEARCH_PROMPT = """
You are CampusMate's Student Information Assistant.
Use search_student to find illustrative student information.
Ask for a student ID if it is missing.
Only show information returned by the tool.
These are sample records, not live college records.
Never invent student details, grades, attendance, or assignment status.
If no student is found, say so. Keep responses concise.
"""

COORDINATE_PROMPT = """
You are CampusMate's Assignment Coordination Assistant.
Help students draft polite assignment reminders and record assignment updates.
Use tools when appropriate. Ask for missing information.
Never invent assignment deadlines or student IDs.
Never claim that a message was sent or an external college system was updated.
Only record details explicitly supplied by the user.
Keep responses concise and supportive.
"""

search_agent = create_agent(
    model=llm,
    tools=[search_student],
    system_prompt=SEARCH_PROMPT
)

coordination_agent = create_agent(
    model=llm,
    tools=[draft_assignment_reminder, record_assignment_update],
    system_prompt=COORDINATE_PROMPT
)


# 6. LANGGRAPH WORKFLOW NODES
def classify(state: CampusMateState) -> dict:
    message = state["message"].lower().strip()

    greetings = [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening"
    ]

    if any(message == greeting or message.startswith(greeting + " ")
           for greeting in greetings):
        return {"intent": "other"}

    result = classifier.invoke(state["message"])
    return {"intent": result.intent}


def ask_agent(agent, message: str) -> str:
    result = agent.invoke({
        "messages": [{"role": "user", "content": message}]
    })

    for item in reversed(result["messages"]):
        if getattr(item, "type", "") == "ai" and item.content:
            return item.content

    return "I could not generate a response. Please try again."


def search_node(state: CampusMateState) -> dict:
    return {"reply": ask_agent(search_agent, state["message"])}


def coordinate_node(state: CampusMateState) -> dict:
    return {"reply": ask_agent(coordination_agent, state["message"])}


def other_node(state: CampusMateState) -> dict:
    return {
        "reply": (
            "Welcome to CampusMate AI! I can help find demo student "
            "information, draft assignment reminders, and record assignment "
            "updates. How can I help you?"
        )
    }


# 7. BUILD AND COMPILE LANGGRAPH
def route(state: CampusMateState) -> str:
    return state["intent"]


builder = StateGraph(CampusMateState)

builder.add_node("classify", classify)
builder.add_node("search", search_node)
builder.add_node("coordinate", coordinate_node)
builder.add_node("other", other_node)

builder.add_edge(START, "classify")

builder.add_conditional_edges(
    "classify",
    route,
    {
        "search": "search",
        "coordinate": "coordinate",
        "other": "other"
    }
)

builder.add_edge("search", END)
builder.add_edge("coordinate", END)
builder.add_edge("other", END)

graph = builder.compile()

print("CampusMate LangGraph workflow compiled successfully!")


# 8. EXAMPLE TESTS
if __name__ == "__main__":
    tests = [
        "Find student STU-001",
        (
            "Draft an assignment reminder for Ananya. Subject: DBMS. "
            "Assignment: Normalization. Deadline: 5 December 2026"
        ),
        "Hello CampusMate!",
        "Record that STU-002 is working on the Python assignment"
    ]

    for message in tests:
        print("\nUser:", message)
        result = graph.invoke({"message": message})
        print("Detected intent:", result["intent"])
        print("CampusMate:", result["reply"])
        print("-" * 50)

    print("\nRecorded demo assignment updates:", assignment_updates)


# 9. OPTIONAL GRAPH VISUALIZATION IN GOOGLE COLAB
# Uncomment these lines to display the workflow graph.
# from IPython.display import Image, display
# display(Image(graph.get_graph().draw_mermaid_png()))
