import os
from google import genai
from google.genai import errors

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def create_gemini_client() -> genai.Client | None:

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)


def get_predefined_or_ai_response(
    user_message: str,
    user_name: str,
    client: genai.Client | None,
    chat_session=None,
) -> str:
    
    cleaned = user_message.strip()
    lowered = cleaned.lower()

    if not cleaned:
        return "Please type a message"
    elif lowered in {"hi", "hello", "hey"}:
        return f"Hello {user_name}! How are you?"
    elif "your name" in lowered or "who are you" in lowered:
        return "I am a Chatbot powered by Gemini."
    elif "thank" in lowered:
        return "You're welcome!"
    elif lowered in {"help", "commands"}:
        return "Ask me anything, or type 'exit' / 'quit' to end the chat."

    try:
        response = chat_session.send_message(cleaned)
        return (response.text or "I didn't receive a text response.").strip()
    except errors.APIError as exc:
        if exc.code == 429:
            return "Free-tier rate limit reached. Please wait a moment and try again."
        return f"Gemini API error ({exc.code}): {exc.message}"
    except Exception:
        return "Sorry, something went wrong"


def run_chatbot() -> None:
    print("Welcome to AI Chatbot!")
    user_name = input("Please enter your name: ").strip() or "Friend"
    print(f"Chatbot: Hello {user_name}! How can I help you?")

    client = create_gemini_client()
    chat_session = None
    if client is not None:
        chat_session = client.chats.create(model="gemini-2.5-flash")

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in {"exit", "quit"}:
            print(f"Chatbot: Goodbye, {user_name}! Have a nice day.")
            break

        reply = get_predefined_or_ai_response(
            user_message=user_input,
            user_name=user_name,
            client=client,
            chat_session=chat_session,
        )
        print(f"Chatbot: {reply}")


if __name__ == "__main__":
    run_chatbot()