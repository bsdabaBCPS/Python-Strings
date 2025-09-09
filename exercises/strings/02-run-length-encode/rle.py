def rle_encode(s: str) -> str:
    """Return RLE-encoded string like '4A3B2C1D2A'."""
    if not s:
        return ""
    out = []
    run_char = s[0]
    run_len = 1
    for ch in s[1:]:
        if ch == run_char:
            run_len += 1
        else:
            out.append(f"{run_len}{run_char}")
            run_char = ch
            run_len = 1
    out.append(f"{run_len}{run_char}")
    return "".join(out)


def rle_decode(s: str) -> str:
    """Decode an RLE string like '4A3B2C1D2A' -> 'AAAABBBCCDAA'."""
    if not s:
        return ""
    out = []
    num = ""
    for ch in s:
        if ch.isdigit():
            num += ch
        else:
            count = int(num) if num else 1
            out.append(ch * count)
            num = ""
    return "".join(out)
