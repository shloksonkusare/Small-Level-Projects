import random

# Predefined translations
TRANSLATIONS = {
    "fix": [
        "I have no idea what was wrong, but it works now.",
        "This bug defeated me for hours.",
        "Please don't ask what I changed."
    ],
    "bug": [
        "The code was haunted.",
        "Edge cases won again.",
        "This should have worked the first time."
    ],
    "final": [
        "This is not final.",
        "I hope no one notices this.",
        "There will be another 'final'."
    ],
    "cleanup": [
        "The code was ugly and I felt guilty.",
        "I removed things that scared me.",
        "This felt productive."
    ],
    "refactor": [
        "The logic is the same, but now even I understand it.",
        "This took longer than writing it originally.",
        "I broke it twice before fixing it."
    ],
    "wip": [
        "This should not be merged.",
        "I panicked and committed anyway.",
        "This is here so I don’t lose it."
    ],
    "temp": [
        "I will forget to remove this.",
        "This is a lie.",
        "This is a permanent temporary fix."
    ],
    "update": [
        "Something changed. What exactly? Unclear.",
        "This sounded better than 'random changes'.",
        "I was told to update it."
    ]
}

# Generic fallback translations
GENERIC_TRANSLATIONS = [
    "I don't fully understand why this works.",
    "This commit is powered by hope.",
    "If this breaks, please revert.",
    "I followed a Stack Overflow answer blindly.",
    "Future me will suffer."
]


def translate_commit(message: str) -> str:
    message = message.lower()

    for keyword, responses in TRANSLATIONS.items():
        if keyword in message:
            return random.choice(responses)

    return random.choice(GENERIC_TRANSLATIONS)


if __name__ == "__main__":
    print("🔄 Git Commit Message Translator")
    print("Type your commit message (or 'exit' to quit)\n")

    while True:
        user_input = input("💬 Commit message: ").strip()
        if user_input.lower() == "exit":
            print("\n👋 May your commits be meaningful.")
            break

        translation = translate_commit(user_input)
        print(f"\n🧠 Translation:\n\"{translation}\"\n")
