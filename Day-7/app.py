import uuid
from graph import run_campusmate

def main():
    print("\nCAMPUSMATE — AI Student Learning Assistant")
    print("Ask about study planning, assignments, quizzes, or CampusMate.")
    print("Type 'quit' to exit.\n")

    thread_id = str(uuid.uuid4())
    while True:
        message = input("\nYou: ").strip()
        if message.lower() in {"quit", "exit"}:
            print("CampusMate: Goodbye! All the best with your studies.")
            break
        if not message:
            print("CampusMate: Please enter a question.")
            continue
        try:
            reply = run_campusmate(message, thread_id)
            print("\nCampusMate:", reply)
        except Exception as exc:
            print("\nCampusMate: I couldn't process that request.")
            print("Please rephrase your question or provide the missing details.")
            print("Technical detail:", exc)

if __name__ == "__main__":
    main()
