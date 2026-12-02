from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from tools import llm, search_knowledge, find_student, make_study_plan, draft_assignment_reminder

class CampusMateState(TypedDict, total=False):
    message: str
    intent: str
    reply: str

class IntentResult(TypedDict):
    intent: Literal["academic", "planning", "assignment", "student_search", "campus", "other"]

def classify(state: CampusMateState) -> dict:
    prompt = f"""
Classify this student message into exactly one category:
academic, planning, assignment, student_search, campus, other.
academic = explain a subject or topic, planning = create a study schedule,
assignment = assignment details or reminder, student_search = look up a demo student,
campus = CampusMate features or campus information, other = greetings/unrelated.
Message: {state['message']}
Return only the category word.
"""
    result = llm.invoke(prompt)
    value = str(result.content).strip().lower().replace(".", "")
    allowed = {"academic", "planning", "assignment", "student_search", "campus", "other"}
    return {"intent": value if value in allowed else "other"}

def respond(state: CampusMateState) -> dict:
    message = state["message"]
    intent = state.get("intent", "other")

    if intent == "student_search":
        reply = find_student(message)
    elif intent == "planning":
        prompt = (
            "Create a realistic study plan. Ask for subjects, topics, available hours "
            "and target date if they are missing. Do not invent the student's timetable.\n"
            + message
        )
        reply = str(llm.invoke(prompt).content)
    elif intent == "assignment":
        prompt = (
            "Help with the student's assignment. You may draft a reminder, but do not "
            "claim it was sent or saved. Never invent a deadline. Ask for missing details.\n"
            + message
        )
        reply = str(llm.invoke(prompt).content)
    elif intent == "academic":
        context = search_knowledge(message)
        prompt = (
            "You are CampusMate, a friendly student tutor. Explain clearly and simply. "
            "Use retrieved context only for claims about CampusMate's own features. "
            "For ordinary academic explanations, answer the student's question. "
            "Ask a follow-up if needed.\n\n"
            f"Retrieved CampusMate context:\n{context}\n\nStudent question: {message}"
        )
        reply = str(llm.invoke(prompt).content)
    elif intent == "campus":
        context = search_knowledge(message)
        prompt = (
            "Answer about CampusMate using only the supplied knowledge. "
            "If it does not contain the answer, say you don't have that information. "
            "Do not invent college timetable, attendance, grades or announcements.\n\n"
            f"Knowledge:\n{context}\n\nQuestion: {message}"
        )
        reply = str(llm.invoke(prompt).content)
    else:
        reply = str(llm.invoke(
            "You are CampusMate, a friendly AI student assistant. "
            "Reply briefly and helpfully. Match the user's language where practical.\n"
            + message
        ).content)
    return {"reply": reply}

builder = StateGraph(CampusMateState)
builder.add_node("classify", classify)
builder.add_node("respond", respond)
builder.add_edge(START, "classify")
builder.add_edge("classify", "respond")
builder.add_edge("respond", END)
graph = builder.compile(checkpointer=InMemorySaver())

def run_campusmate(message: str, thread_id: str) -> str:
    result = graph.invoke(
        {"message": message},
        config={"configurable": {"thread_id": thread_id}}
    )
    return result.get("reply", "I could not prepare a response.")
