# Day 6 – CampusMate: AI Student Assistant

## Overview
CampusMate is an AI-powered student assistant built using **Google Gemini, LangChain, and LangGraph**. It uses an intent-routing workflow to understand student queries and direct them to the appropriate AI agent.

The system identifies whether a student wants to search for information, coordinate assignment-related activities, or ask a general question.

## Features

- **Intent Classification:** Classifies user queries into Search, Coordinate, or Other categories.
- **Student Search:** Searches sample student records using student IDs.
- **Assignment Reminder:** Generates assignment reminder messages.
- **Assignment Update:** Records assignment updates in temporary in-memory storage.
- **AI Agents:** Uses separate search and coordination agents to handle different tasks.
- **LangGraph Workflow:** Routes queries through the appropriate nodes based on the detected intent.
- **General Conversation:** Responds to greetings and other general queries.

## Technologies Used

- Python
- Google Gemini
- LangChain
- LangGraph
- Pydantic
- Google Colab

## Workflow

1. The student enters a query.
2. The Gemini model classifies the query using structured output.
3. LangGraph identifies the intent.
4. The query is routed to the appropriate node:
   - **Search:** Handles student information searches.
   - **Coordinate:** Handles assignment reminders and updates.
   - **Other:** Handles general conversations.
5. The selected agent processes the request and generates a response.

## Project Structure

```text
Day-6/
├── Day6_CampusMate_Gemini.ipynb
├── Day6_CampusMate_Gemini.py
└── README.md
```

## API Configuration

The project uses a Google Gemini API key.

In Google Colab:
1. Open the Secrets section.
2. Add a secret named `GOOGLE_API_KEY`.
3. Paste your Gemini API key.
4. Enable notebook access to the secret.

## How to Run

1. Open the `.ipynb` file in Google Colab.
2. Configure the Gemini API key.
3. Run the installation cell.
4. Run the implementation cell.
5. Enter sample queries and observe the agent responses and routing.

## Learning Outcomes

- Understanding AI agents and intent classification.
- Working with LangChain agents and custom tools.
- Implementing structured output using Pydantic.
- Building conditional workflows using LangGraph.
- Understanding how multiple agents work together.

## Note

This is a prototype using sample student records and temporary in-memory assignment updates. It does not connect to a live college database.
