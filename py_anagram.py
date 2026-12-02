def anagram(s1: str, s2: str) -> bool:
    str1 = s1.replace(" ", "").lower()
    str2 = s2.replace(" ", "").lower()

    return sorted(str1) == sorted(str2)
