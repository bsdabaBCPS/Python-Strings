def group_anagrams(words: list[str]) -> list[list[str]]:
    buckets: dict[str, list[str]] = {}
    for w in words:
        sig = "".join(sorted(w))
        buckets.setdefault(sig, []).append(w)
    out = []
    for group in buckets.values():
        out.append(sorted(group))
    return out
