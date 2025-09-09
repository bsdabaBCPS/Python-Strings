def _shift_char(ch: str, k: int) -> str:
    if "a" <= ch <= "z":
        base = ord("a")
        return chr(base + ((ord(ch) - base + k) % 26))
    if "A" <= ch <= "Z":
        base = ord("A")
        return chr(base + ((ord(ch) - base + k) % 26))
    return ch


def encrypt(text: str, k: int) -> str:
    k = k % 26
    return "".join(_shift_char(c, k) for c in text)


def decrypt(text: str, k: int) -> str:
    k = k % 26
    return "".join(_shift_char(c, -k) for c in text)
