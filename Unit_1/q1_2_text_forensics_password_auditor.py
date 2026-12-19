# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question    : 1.2 - Text Forensics & Password Policy Auditor

"""Analyses a paragraph (counts, character breakdown, palindromes, reversed
words, masked preview) and audits a password against 5 security rules."""

import string


def mask_token(token):
    """Mask e-mail addresses and phone numbers using slicing."""
    core = token.strip(".,;:!?()")
    if "@" in core and "." in core.split("@")[-1]:
        local, domain = core.split("@", 1)
        masked = local[:2] + "*" * (len(local) - 2) + "@" + domain
        return token.replace(core, masked)
    digits = core.replace("-", "").replace("+", "")
    if digits.isdigit() and len(digits) >= 10:
        masked = "*" * (len(core) - 4) + core[-4:]
        return token.replace(core, masked)
    return token


def analyse_text(text):
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

    upper = lower = digits = special = spaces = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1

    palindromes = []
    for w in words:
        clean = "".join(c for c in w if c.isalnum()).lower()
        if len(clean) > 1 and clean == clean[::-1] and clean not in palindromes:
            palindromes.append(clean)

    reversed_words = [w[::-1] for w in words]
    masked_preview = " ".join(mask_token(w) for w in words)

    print("\n" + "=" * 50)
    print("TEXT FORENSICS REPORT")
    print("=" * 50)
    print(f"Word count        : {len(words)}")
    print(f"Sentence count    : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase letters : {upper}")
    print(f"  Lowercase letters : {lower}")
    print(f"  Digits            : {digits}")
    print(f"  Special symbols   : {special}")
    print(f"  Spaces            : {spaces}")
    print(f"Palindrome words  : {palindromes if palindromes else 'None'}")
    print(f"Reversed words    : {' '.join(reversed_words)}")
    print(f"Masked preview    : {masked_preview}")


def audit_password(pwd):
    rules = [
        ("Length >= 10",         len(pwd) >= 10),
        ("Upper & lower case",   any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit",     any(c.isdigit() for c in pwd)),
        ("Contains a symbol",    any(c in string.punctuation for c in pwd)),
        ("No spaces",            " " not in pwd),
    ]
    score = sum(1 for _, ok in rules if ok)

    print("\n" + "=" * 50)
    print("PASSWORD POLICY AUDIT")
    print("=" * 50)
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    else:
        label = "Strong"
    print(f"Strength score: {score}/5  ({label})")


def main():
    print("Tip: include an e-mail or phone number in the paragraph to see masking.")
    text = input("Enter a multi-word paragraph:\n> ")
    if not text.strip():
        print("Empty paragraph, nothing to analyse.")
        return
    password = input("Enter a candidate password: ")
    analyse_text(text)
    audit_password(password)


if __name__ == "__main__":
    main()
