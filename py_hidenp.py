def hidenp(small: str, big: str) -> bool:
    i = 0

    for char in big:
        if i < len(small) and small[i] == char:
            i += 1

    return i == len(small)
