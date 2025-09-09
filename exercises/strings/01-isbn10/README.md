# 01 — ISBN-10 Validator

## Story
The library wants to validate old ISBN-10 numbers typed by volunteers. Your job is to check if a submitted code is valid, even if it contains hyphens.

## Task
Implement `validate_isbn10(code: str) -> bool`.
- Allow hyphens anywhere; ignore them for validation.
- After removing hyphens, there must be **exactly 10** characters.
- The first 9 must be digits. The **last** may be a digit or **'X'** (which means 10). Lowercase 'x' is allowed and should be treated as 10.

**Checksum rule** (mod 11):  
Sum of `digit * position` for positions 1..10 must be divisible by 11. For the last char, use 10 for 'X'/'x'.

## Examples
- `"3-598-21508-8"` → True  
- `"3-598-21508-9"` → False  
- `"3598215088"` → True  
- `"359821507X"` → True (last X means 10)  
- `"359821507x"` → True  
- `"359821507A"` → False (invalid char)  
- `"359821508"` → False (only 9 chars)

## Constraints
- Standard library only. No external packages.

## Edge Cases
- Hyphens everywhere but total filtered length ≠ 10 → False
- Non-digit/non-X character → False

## Hints
- Normalize: remove hyphens, lower the string, validate allowed chars and length.
- Accumulate checksum with a loop over positions 1..10.
- Return True iff checksum % 11 == 0.
