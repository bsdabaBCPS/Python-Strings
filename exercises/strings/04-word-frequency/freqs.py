def word_freqs(text: str) -> dict[str, int]:
    t = text.lower()
    tokens = []
    cur = []
    for ch in t:
        if ch.isalnum() or ch == "-":
            cur.append(ch)
        else:
            if cur:
                tokens.append("".join(cur))
                cur = []
    if cur:
        tokens.append("".join(cur))
    freqs: dict[str, int] = {}
    for w in tokens:
        freqs[w] = freqs.get(w, 0) + 1
    return freqs


def top_k(text: str, k: int) -> list[tuple[str, int]]:
    freqs = word_freqs(text)
    items = sorted(freqs.items(), key=lambda kv: (-kv[1], kv[0]))
    return items[:k]
