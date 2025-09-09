# 03 — Caesar Cipher

## Story
You’ve intercepted messages. Use a Caesar cipher to **shift** letters by `k`. Preserve case; leave non-letters (spaces, digits, punctuation) unchanged.

## Tasks
- `encrypt(text: str, k: int) -> str`
- `decrypt(text: str, k: int) -> str`  (reverse shift)

`k` may be negative or larger than 26 (use modulo).

## Examples
- `encrypt("Hello, World!", 5) -> "Mjqqt, Btwqi!"`
- `decrypt("Mjqqt, Btwqi!", 5) -> "Hello, World!"`
- `encrypt("Zz", 1) -> "Aa"` (wrap)
- `encrypt("Hello", 31) -> "Mjqqt"` (since 31 % 26 == 5)

## Hints
- Use `ord()` and `chr()`; handle A–Z and a–z separately.
- Normalize `k` with `k % 26`.
