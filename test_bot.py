import requests

# 15 Real-world customer questions covering all business areas
questions = [
    "What is the warranty period for the smart locks?",
    "How do I install the Vision lock?",
    "Does it work with Apple HomeKit?",
    "What is your return policy?",
    "Where is my order #12345? It hasn't arrived!", # Out of scope (should trigger link)
    "Do you sell bicycles?", # Out of scope (should trigger link)
    "How do I change the battery?",
    "Is the lock waterproof for outdoor use?",
    "What is the backset size for the deadbolt?",
    "Do you offer a discount for heroes or first responders?",
    "How do I set up the Airbnb integration?",
    "What happens if I lose my phone?",
    "Can I use the lock without Wi-Fi?",
    "Do you ship to Canada?",
    "What is your privacy policy regarding facial recognition?"
]

url = "http://127.0.0.1:8000/ask"

print("🚀 STARTING AUTOMATED STRESS TEST...\n")

for i, q in enumerate(questions, 1):
    print(f"--- Question {i}: {q} ---")
    try:
        res = requests.post(url, json={"question": q})
        data = res.json()
        print(f"✅ Answer: {data['answer']}")
        print(f"🤖 Can Answer: {data['can_answer']}")
    except Exception as e:
        print(f"❌ Error: {e}")
    print("\n")

print("🎉 STRESS TEST COMPLETE!")
