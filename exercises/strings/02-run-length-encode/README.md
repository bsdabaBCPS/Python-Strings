# 02 — Run-Length Encoding

## Story
You’re compressing telemetry logs with a simple **Run-Length Encoding (RLE)**: store how many times a character repeats consecutively.

## Tasks
Implement two functions:
- `rle_encode(s: str) -> str`  
  Convert `"AAAABBBCCDAA"` to `"4A3B2C1D2A"`. For empty string, return `""`.
- `rle_decode(s: str) -> str`  
  Convert `"4A3B2C1D2A"` back to `"AAAABBBCCDAA"`. Digits always represent counts (>=1) for the following single character.

## Examples
- `rle_encode("WWWWBWWWW") -> "4W1B4W"`
- `rle_decode("4W1B4W") -> "WWWWBWWWW"`
- `rle_encode("") -> ""`
- `rle_decode("") -> ""`

## Constraints
- Standard library only. Treat input as literal characters; you don’t need to escape digits.

## Edge Cases
- Single character: `"A" -> "1A"`
- Long runs: `"AAAAA" -> "5A"`
- Mixed digits in data are fine for **encode**; for **decode** you must parse count(s) until the next non-digit.

## Hints
- ENCODE: scan once, track current run length.
- DECODE: accumulate digits into a number, then repeat next char.
