def whisper_cipher(text: str, shift: int) -> str:
    result = ""

    shift = shift % 26

    for char in text:
        if char.isupper():
            new_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            result += new_char

        elif char.islower():
            new_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            result += new_char

        else:
            result += char

    return result
