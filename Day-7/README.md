# CampusMate — AI Student Learning Assistant

CampusMate is an AI student assistant based on the capabilities developed in the CampusMate Day 4, Day 5 and Day 6 practice work. This package follows the same VS Code project layout as the supplied reference project.

## What this version does

1. Accepts a student's message in natural language.
2. Classifies the message into academic, planning, assignment, student search, campus or other.
3. Uses Gemini to respond to academic and study-planning questions.
4. Searches the CampusMate knowledge facts for supported information about the assistant.
5. Can look up illustrative student records and draft assignment reminders.
6. Uses a LangGraph workflow and in-memory conversation checkpointing.

**Important:** the student records are demo examples, not live college records. Assignment reminders are drafts only and are not sent.

## Project structure

```text
CampusMate/
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── data/
│   └── (local data files can be added here)
└── tests/
    └── test.csv
```

## Setup on Windows (VS Code)

Open the CampusMate folder in VS Code, then open Terminal:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your Gemini API key:

```env
GOOGLE_API_KEY=your_actual_key
GEMINI_MODEL=gemini-2.5-flash
```

Do not share `.env` or upload it to GitHub.

## Run

```powershell
python app.py
```

## Example prompts

```text
Explain normalization in DBMS in simple words.
Create a study plan for Python and DBMS. I can study 3 hours daily.
Find student S101.
Draft a reminder for Ananya about the DBMS assignment due on 2026-12-05.
What can CampusMate help me with?
```

## Tests to perform

- Ask an academic question and check that a student-friendly explanation is returned.
- Ask for a study plan and provide subjects and available hours.
- Search for demo student S101.
- Ask for an assignment reminder with a confirmed deadline.
- Ask for the exact college timetable or attendance percentage and verify that CampusMate does not invent live college information.

## Concepts represented

- Gemini API configuration
- LangChain model and tool integration
- Structured intent classification
- LangGraph state workflow and conditional intent handling
- Knowledge retrieval from CampusMate facts
- Demo student lookup
- Assignment reminder drafting
- Conversation thread memory

## Current limitations

- The knowledge retrieval in this starter package is a lightweight lexical search. The original Day 5 work demonstrates Chroma and HuggingFace embeddings; those are not enabled in this compact VS Code package.
- The Day 4 Google Sheets practice integration is not connected here.
- Student records are illustrative examples only.
- Conversation memory uses `InMemorySaver` and is lost when the process stops.
- No live college timetable, attendance system, grades database or messaging integration is connected.
- This is a learning project, not a production college system.
