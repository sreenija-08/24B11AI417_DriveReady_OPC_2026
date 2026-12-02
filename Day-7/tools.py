import os
import re
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError(
        "GOOGLE_API_KEY is missing. Add your Gemini API key to the local .env file. "
        "Never upload .env to GitHub."
    )

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    temperature=0.2
)

# Practice knowledge based on the CampusMate Day 5 knowledge base.
CAMPUSMATE_FACTS = [
    "CampusMate is an AI student learning assistant for academic questions, study planning, assignments, quizzes and study-time management.",
    "CampusMate can classify student queries into Academic, Study Planning, Assignment, Campus or Other categories.",
    "CampusMate can create a personalized study plan from subjects, topics, available time and student goals.",
    "A study plan is a suggestion and should be adjusted to the student's classes, deadlines and personal needs.",
    "CampusMate can generate multiple-choice practice questions with answers and explanations.",
    "Practice quiz questions are learning aids and are not official examination questions.",
    "CampusMate can extract assignment subject, title, deadline, priority and status when details are provided.",
    "If an assignment deadline is missing, CampusMate must ask the student and must never invent a deadline.",
    "CampusMate can calculate study hours from durations supplied by the student.",
    "CampusMate uses Google Gemini as its language model and LangChain for tools and workflows.",
    "The knowledge base contains general CampusMate information, not a live college database.",
    "CampusMate must not invent student IDs, grades, attendance, assignment submissions or college announcements.",
    "CampusMate must protect private student information and must not reveal another student's personal data.",
    "CampusMate can draft assignment reminders, but it does not send messages unless a separate authorized messaging integration exists.",
    "The Day 4 Google Sheets integration is a practice demonstration, not a live college database.",
    "Students should verify important deadlines, examination schedules and official academic information with their college or faculty."
]

DEMO_STUDENTS = {
    "S101": {"student_id": "S101", "student_name": "Ananya", "email": "ananya@example.com", "course": "AIML", "year": "3", "assignment_status": "DBMS assignment pending"},
    "S102": {"student_id": "S102", "student_name": "Rahul", "email": "rahul@example.com", "course": "CSE", "year": "3", "assignment_status": "Python assignment in progress"},
    "S103": {"student_id": "S103", "student_name": "Sneha", "email": "sneha@example.com", "course": "AIML", "year": "3", "assignment_status": "AI assignment completed"}
}

def search_knowledge(question: str, k: int = 4) -> str:
    terms = set(re.findall(r"[a-zA-Z0-9]+", question.lower()))
    ranked = []
    for fact in CAMPUSMATE_FACTS:
        fact_terms = set(re.findall(r"[a-zA-Z0-9]+", fact.lower()))
        score = len(terms & fact_terms)
        if score:
            ranked.append((score, fact))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return "\n".join(fact for _, fact in ranked[:k]) or "NO_KNOWLEDGE_FOUND"

def find_student(search_text: str) -> str:
    query = search_text.lower().strip()
    for student_id, record in DEMO_STUDENTS.items():
        if query in student_id.lower() or query in record["student_name"].lower() or query in record["email"].lower():
            return str(record)
    return "No matching demo student found. Please provide a valid student ID, name or email."

def make_study_plan(subjects: str, available_hours: str, goals: str = "") -> str:
    return str(llm.invoke(
        f"Create a practical student study plan. Subjects: {subjects}. "
        f"Available hours: {available_hours}. Goals: {goals}. "
        "Use a clear day-wise table and include breaks."
    ).content)

def draft_assignment_reminder(student_name: str, subject: str, assignment_title: str, deadline: str) -> str:
    if not all(x.strip() for x in [student_name, subject, assignment_title, deadline]):
        return "Please provide the student name, subject, assignment title and confirmed deadline."
    return (
        f"Hello {student_name},\n\nThis is a friendly reminder about your "
        f"{assignment_title} for {subject}. Please complete it by {deadline}.\n\n"
        "Thank you!\nCampusMate AI\n\n(Draft only — not sent.)"
    )
