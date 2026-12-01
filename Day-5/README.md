# DriveReady OPC 2026 – Day 5

## Project: CampusMate – RAG-Based Agentic AI Student Assistant

**LLM:** Google Gemini 3.8 Flash

### 1. Overview

CampusMate is an AI-powered student learning assistant developed using Google Gemini, LangChain, and Retrieval-Augmented Generation (RAG).

This project extends the previous CampusMate tasks by introducing a knowledge base that allows the AI agent to retrieve relevant information before answering student questions.

It also includes conversation memory, knowledge retrieval, guardrails, and evaluation tests to improve the reliability of responses.

### 2. Features

1. **CampusMate Knowledge Base:** Stores information about CampusMate features, study planning, quizzes, assignments, and student support.
2. **RAG Implementation:** Retrieves relevant information from the knowledge base before generating answers.
3. **Text Embeddings:** Converts knowledge-base facts into numerical representations using Sentence Transformers.
4. **Chroma Vector Database:** Stores embeddings and retrieves relevant information based on student queries.
5. **Knowledge Search Tool:** Searches the CampusMate knowledge base using a custom LangChain tool.
6. **AI Agent:** Uses Gemini and the retrieval tool to answer student questions.
7. **Conversation Memory:** Maintains conversation history using LangGraph memory.
8. **Separate Conversation Threads:** Keeps different students' conversation histories separate using thread IDs.
9. **Unknown Question Handling:** Avoids inventing answers when information is unavailable.
10. **Evaluation and Testing:** Performs retrieval tests and unknown-question tests and calculates the overall pass rate.

### 3. Technologies Used

- Python
- Google Gemini 3.8 Flash API
- LangChain
- LangGraph
- ChromaDB
- Hugging Face Sentence Transformers
- Embeddings: `all-MiniLM-L6-v2`
- Google Colab

### 4. Installation

Install the required dependencies:

```bash
pip install -U langchain langchain-core langchain-google-genai langchain-chroma chromadb langchain-huggingface sentence-transformers langgraph pydantic
```

### 5. API Configuration

1. Generate a Gemini API key using Google AI Studio.
2. Open Google Colab Secrets.
3. Add a secret named `GOOGLE_API_KEY`.
4. Paste your API key.
5. Enable Notebook access.

### 6. How to Run

1. Open `Day5_CampusMate_Gemini.ipynb` in Google Colab.
2. Configure the Gemini API key in Secrets.
3. Run the installation cell.
4. Run the remaining cells in order.
5. Wait for the embedding model to download.
6. Test CampusMate using the sample student questions.
7. Review the retrieval tests and final evaluation results.

### 7. Learning Outcomes

- Understanding Retrieval-Augmented Generation (RAG).
- Creating embeddings using Sentence Transformers.
- Working with Chroma vector databases.
- Integrating Gemini API with LangChain agents.
- Implementing custom retrieval tools.
- Managing conversation memory using LangGraph.
- Applying AI guardrails and unknown-question handling.
- Evaluating retrieval accuracy and response reliability.

### 8. Conclusion

CampusMate demonstrates how RAG can improve an AI student assistant by retrieving relevant information from a dedicated knowledge base before generating responses.

By combining Gemini, LangChain, ChromaDB, embeddings, and conversation memory, CampusMate provides a foundation for a more reliable and context-aware student assistance system.

**Note:** The knowledge base contains demonstration facts about CampusMate. It is not connected to a live college database.
