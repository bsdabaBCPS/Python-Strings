def slugify(text: str) -> str:
    t = text.lower()
    tokens = []
    cur = []
    for ch in t:
        if ch.isalnum():
            cur.append(ch)
        else:
            if cur:
                tokens.append("".join(cur))
                cur = []
    if cur:
        tokens.append("".join(cur))
    return "-".join(tokens)
