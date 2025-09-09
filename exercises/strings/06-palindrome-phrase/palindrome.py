def is_palindrome_phrase(text: str) -> bool:
    filtered = [ch.lower() for ch in text if ch.isalnum()]
    i, j = 0, len(filtered) - 1
    while i < j:
        if filtered[i] != filtered[j]:
            return False
        i += 1
        j -= 1
    return True
