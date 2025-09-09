# Lesson 2 — Python Strings (Problem-Solving Pack)

This lesson blends **condensed slides** with **mini-Exercism/LeetCode-style** string problems. You’ll practice normalization, parsing, and careful problem solving—not just syntax.

## Quick Recap
- **Strings** are sequences of Unicode characters. Python has no `char` type; a single character is a length-1 string.
- **Indexing** (0-based, negative allowed): `s[0]`, `s[-1]`
- **Slicing**: `s[start:end:step]` where `end` is exclusive
- **Normalization**: plan to `lower()` and `strip()` early; treat punctuation deliberately
- **Common methods**: `upper()`, `lower()`, `strip()`, `split()`, `'sep'.join(list)`, `replace(old, new)`
- **Heuristics**: read → restate → tiny examples → list edge cases → plan → implement → self-test

## Flow (≈35–45 min)
1. **Check-in (1–2 min)**: Edit `exercises/checkin.js` with a one-sentence plan for reading string problems.
2. **Core problems (choose 4 to complete):**
   - 01 — ISBN-10 Validator
   - 02 — Run-Length Encoding (encode + decode)
   - 03 — Caesar Cipher (encrypt + decrypt)
   - 06 — Palindrome Phrase
3. **Optional problems (time permitting):**
   - 04 — Word Frequency (Top-K optional)
   - 05 — Anagram Buckets
   - 99 — Slugify
4. Click **Run**. ✅ = passed; ❌ = failed (a short hint appears).
5. When **all required** tests pass (plus the check-in), a **submission token** prints. Submit it on Canvas.

## Rules
- Edit only files under `exercises/` and `exercises/checkin.js`.
- Don’t edit `tests/` or `main.py`.
- Read function docstrings + exercise README for spec and examples.
