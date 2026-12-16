passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for password in passwords:
    if len(password) < 8:
        print(f"{password} -> WEAK (shorter than 8)")
    elif not any(char.isdigit() for char in password):
        print(f"{password} -> WEAK (no digit)")
    elif not any(char.isupper() for char in password):
        print(f"{password} -> WEAK (no uppercase letter)")
    else:
        print(f"{password} -> STRONG")
