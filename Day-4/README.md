# DriveReady OPC 2026 – Day 4

## Project: CampusMate – Agentic AI Student Assistant

**LLM:** Google Gemini 3.8 Flash

### 1. Overview

CampusMate is an Agentic AI student assistant developed using Google Gemini API and LangChain. It helps students manage their academic information, find student records, generate assignment reminders, and maintain assignment updates.

This project extends the Day-2 and Day-3 CampusMate applications by integrating Google Sheets, structured data extraction, custom tools, and agent-based decision-making.

### 2. Features

1. **Student Record Lookup:** Searches student information using student ID.
2. **Assignment Reminder Generation:** Creates polite assignment reminders containing subject, assignment title, and deadline.
3. **Structured Assignment Extraction:** Uses Pydantic to extract student ID, name, subject, assignment title, deadline, priority, and status from student messages.
4. **Assignment Update Management:** Saves verified assignment updates into Google Sheets.
5. **Custom AI Tools:** Provides tools for student lookup, reminder generation, and assignment logging.
6. **Tool Description Comparison:** Demonstrates the difference between poorly described and clearly named AI tools.
7. **Agent Execution Trace:** Tracks model calls, tool calls, and tool results.
8. **Conversation History:** Maintains conversation messages during the interaction session.

### 3. Technologies Used

- Python
- Google Gemini 3.8 Flash API
- LangChain
- LangChain Agents (`create_agent`)
- Pydantic
- Google Sheets API
- gspread
- Google Colab

### 4. Installation

Install the required dependencies:

```bash
pip install -U langchain langchain-google-genai gspread pydantic
```

### 5. API Configuration

**Gemini API:**
- Generate a Gemini API key using Google AI Studio.
- Open Google Colab Secrets.
- Add a secret named `GOOGLE_API_KEY`.
- Paste your API key and enable Notebook access.

**Google Sheets Authentication:**
- Run the notebook.
- Authenticate using your Google account when prompted.
- Allow the requested Google Sheets permissions.

### 6. How to Run

1. Open `Day4_CampusMate_Gemini.ipynb` in Google Colab.
2. Configure the Gemini API key in Secrets.
3. Run the installation cell.
4. Run the remaining cells in order.
5. Authenticate your Google account when requested.
6. Interact with CampusMate through the agent test examples.

### 7. Learning Outcomes

- Integrating Gemini API with LangChain agents.
- Creating structured outputs using Pydantic.
- Connecting Python applications with Google Sheets.
- Developing custom tools for AI agents.
- Understanding tool descriptions and tool selection.
- Analyzing agent execution traces.
- Building practical Agentic AI applications.

### 8. Conclusion

CampusMate demonstrates how Agentic AI can support students by combining language models, structured data extraction, custom tools, and Google Sheets integration to manage student and assignment information efficiently.

**Note:** The project currently uses sample student records for demonstration. It is not connected to a live college database.
