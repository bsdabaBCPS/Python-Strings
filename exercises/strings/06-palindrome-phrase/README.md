# 06 — Palindrome Phrase

## Story
Detect palindromes while ignoring punctuation, spaces, and case.

## Task
Implement `is_palindrome_phrase(text: str) -> bool`.
- Consider **only** alphanumeric characters; ignore others.
- Case-insensitive.

## Examples
- `"A man, a plan, a canal: Panama"` → True
- `"No 'x' in Nixon"` → True
- `"abc"` → False
- `""` → True

## Hints
- Filter with `ch.isalnum()` and lower the result.
- Compare with its reverse or use two pointers.
