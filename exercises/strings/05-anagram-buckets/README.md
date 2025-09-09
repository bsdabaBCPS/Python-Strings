# 05 — Anagram Buckets

## Story
Group words that are anagrams of each other.

## Task
Implement `group_anagrams(words: list[str]) -> list[list[str]]`.
- Words belong to the same group if their **sorted letters** match.
- Return a list of groups; each group sorted lexicographically.
- The overall list can be in any order (tests will account for that).

## Examples
`["eat","tea","tan","ate","nat","bat"]` → `[["ate","eat","tea"],["nat","tan"],["bat"]]`

## Hints
- Use a dict: signature → list.
- Signature = `"".join(sorted(word))`.
