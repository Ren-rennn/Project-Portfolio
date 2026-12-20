from google import genai

api_key = input("Input your API key: ").strip()
client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"
MAX_MESSAGES = 6

history = []
total_tokens = 0

print("\nUntoken backend active! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower() == "quit":
        break

    history.append(f"User: {user_input}")
    window = history[-MAX_MESSAGES:]
    prompt = "\n".join(window)

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )

    except Exception as exc:
        print(f"Error: {exc}\n")
        history.pop()
        continue

    reply = (response.text or "").strip()
    print(f"\nAI: {reply}")
    history.append(f"AI: {reply}")

    usage = response.usage_metadata
    used = getattr(usage, "total_token_count", 0) or 0
    total_tokens += used
    print(
        f"[UnToken] Sent {len(window)}/{len(history)} msgs | "
        f"Turn tokens: {used} | Session total: {total_tokens}\n"
    )