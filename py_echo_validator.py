def echo_validator(text: str) -> bool:
    cleaned = ""

    for char in text:
        if char.isalpha():
            cleaned += char.lower()

    if not cleaned:
        return False

    return cleaned == cleaned[::-1]
