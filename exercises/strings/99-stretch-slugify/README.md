# 99 — Slugify (Stretch)

## Story
You’re preparing blog URLs.

## Task
Implement `slugify(text: str) -> str` that:
- lowercases
- treats any non-alphanumeric as a separator
- collapses multiple separators to a single `-`
- trims leading/trailing `-`

## Examples
- `"Hello, World!  Python > JS?"` → `"hello-world-python-js"`
- `"--Already--Sluggy--"` → `"already-sluggy"`

## Hints
- Build token list by scanning; join with `-`.
