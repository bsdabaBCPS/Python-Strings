# 04 — Word Frequency

## Story
Given text, count how often each word appears.

## Task
Implement `word_freqs(text: str) -> dict[str, int]`.
- Lowercase all words.
- Treat letters/digits/hyphen `'[a-z0-9-]'` as part of words; everything else is a separator.
- Consecutive separators collapse.

**Optional:** `top_k(text: str, k: int) -> list[tuple[str,int]]` sorted by count desc, then word asc.

## Examples
- `word_freqs("A man, a plan, a canal — Panama!") -> {'a':3,'man':1,'plan':1,'canal':1,'panama':1}`
- `top_k("a a a b b c", 2) -> [('a',3),('b',2)]`

## Hints
- Normalize to lowercase.
- Build tokens by scanning and splitting on non `[a-z0-9-]`.
