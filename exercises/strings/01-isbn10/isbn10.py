def validate_isbn10(code: str) -> bool:
    """
    Return True if `code` is a valid ISBN-10 per the checksum rule (mod 11).
    Hyphens allowed; last char may be 'X' or 'x' meaning 10.
    """
    # TODO: implement
    s = code.replace("-", "").strip()
    if len(s) != 10:
        return False
    total = 0
    for i, ch in enumerate(s, start=1):
        if i == 10 and ch in ("X", "x"):
            val = 10
        elif ch.isdigit():
            val = int(ch)
        else:
            return False
        total += val * i
    return (total % 11) == 0
