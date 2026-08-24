# Knowledge Base: Dictionary mapping user inputs to bot responses
KNOWLEDGE_BASE = {
    "hello": "Hello! Welcome to DecodeLabs. How can I assist you today?",
    "hi": "Hi there! What can I help you with?",
    "who are you": "I am a Rule-Based AI Chatbot built on deterministic logic.",
    "what is ai": "AI stands for Artificial Intelligence, enabling machines to simulate human logic.",
    "courses": "We offer tracks in AI, Data Science, and Software Engineering.",
    "help": "You can ask me about AI, courses, or who I am. Type 'exit' or 'bye' to quit."
}

def chatbot():
    print("--- DecodeLabs AI Assistant ---")
    print("Type 'exit' or 'bye' to terminate the session.\n")

    # Infinite Processing Loop
    while True:
        raw_input = input("You: ")
        clean_input = raw_input.lower().strip()

        if clean_input in ["exit", "bye", "quit"]:
            print("Bot: Goodbye! Have a great day.")
            break

        if not clean_input:
            continue

        response = KNOWLEDGE_BASE.get(
            clean_input, 
            "I'm sorry, I don't understand that query yet. Type 'help' for available topics."
        )

        print(f"Bot: {response}\n")

if __name__ == "__main__":
    chatbot()