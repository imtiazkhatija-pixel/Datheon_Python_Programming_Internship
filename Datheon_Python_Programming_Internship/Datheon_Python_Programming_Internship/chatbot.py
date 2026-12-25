"""Rule-based FAQ chatbot. Run: python chatbot.py"""
import json
import re
from pathlib import Path

FAQ_FILE = Path(__file__).with_name("data") / "sample_faq.json"

def load_faq():
    try:
        with FAQ_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not load FAQ data: {exc}")
        return {"greetings": ["hello", "hi"], "faqs": []}

def normalize(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def find_answers(message, data):
    """Return all FAQ answers that match the user's message."""
    text = normalize(message)
    matches = []
    for faq in data.get("faqs", []):
        question = normalize(faq.get("question", ""))
        keywords = [word for word in re.findall(r"[a-z]{3,}", question)
                    if word not in {"what", "your", "how", "when", "will", "from", "after"}]
        patterns = {
            "hours": r"\b(hours?|timings?|open|close|working time)\b",
            "submit": r"\b(submit|submission|upload|github|project)\b",
            "certificate": r"\b(certificate|certification|credential)\b",
        }
        matched = any(re.search(pattern, text) for pattern in patterns.values()
                      if any(term in question for term in
                             ({"hours", "operation"} if "hours" in question else
                              {"submit", "project"} if "submit" in question else
                              {"certificate"})))
        keyword_hits = sum(1 for word in set(keywords) if word in text)
        if matched or keyword_hits >= 2:
            matches.append(faq["answer"])
    return list(dict.fromkeys(matches))

def main():
    data = load_faq()
    greetings = [normalize(item) for item in data.get("greetings", [])]
    print("\n" + "=" * 58)
    print("             DATHEON STUDENT SUPPORT BOT")
    print("=" * 58)
    print("Ask about working hours, project submission, or certificates.")
    print("Type bye, exit, or quit to close the chat.\n")

    while True:
        message = input("You: ").strip()
        if not message:
            print("Bot: Please type a question so I can help.")
            continue
        text = normalize(message)

        if text in {"bye", "exit", "quit"}:
            print("Bot: Goodbye! Best of luck with your internship.")
            break
        if text in greetings or re.search(r"\b(hello|hi|hey)\b", text):
            print("Bot: Hello! Welcome to Datheon student support. How can I help?")
            continue

        answers = find_answers(text, data)
        if answers:
            for answer in answers:
                print(f"Bot: {answer}")
        else:
            print("Bot: Sorry, I couldn't match that question.")
            print("     Try asking about working hours, project submission, or certificate.")

if __name__ == "__main__":
    main()
