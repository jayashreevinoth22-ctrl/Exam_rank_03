def cryptic_sorter(strings: list[str]) -> list[str]:
    def sort_key(s):
        vowels = sum(1 for char in s.lower() if char in "aeiou")
        return (len(s), s.lower(), vowels)

    result = strings.copy()
    n = len(result)

    for i in range(n):
        for j in range(0, n - i - 1):
            if sort_key(result[j]) > sort_key(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]

    return result
