# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 1
# Question: 1.2

import string

def audit_text(paragraph, password):
    words = paragraph.split()
    sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    counts = {
        "uppercase": sum(ch.isupper() for ch in paragraph),
        "lowercase": sum(ch.islower() for ch in paragraph),
        "digits": sum(ch.isdigit() for ch in paragraph),
        "special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
        "spaces": sum(ch.isspace() for ch in paragraph)
    }
    palindrome_words = [w for w in words if len(w) > 1 and w.lower().strip(string.punctuation) ==
                        w.lower().strip(string.punctuation)[::-1]]
    reversed_words = [w[::-1] for w in words]

    rules = {
        "Length at least 10": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }
    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    for key, value in counts.items():
        print(f"{key.title()}: {value}")
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)
    print("Masked paragraph preview:", paragraph[:3] + "*" * max(0, len(paragraph)-6) + paragraph[-3:] if len(paragraph) > 6 else "*" * len(paragraph))
    print("\n--- PASSWORD POLICY ---")
    for rule, passed in rules.items():
        print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    score = sum(rules.values())
    print(f"Strength score: {score}/5")

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    audit_text(paragraph, password)

if __name__ == "__main__":
    main()
