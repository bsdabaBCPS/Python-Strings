# Do not edit. Runner imports this file to know what to test.

# Required exercises for completion:
# 01, 02, 03, 06 (ISBN-10, RLE, Caesar, Palindrome) + check-in.
# Others are optional but included in tests for visibility.

EXERCISES = [
    # 01 — ISBN-10
    {
        "module": "exercises.strings.01-isbn10.isbn10".replace("-", "_"),
        "function": "validate_isbn10",
        "cases": [
            {"args": ["3-598-21508-8"], "expect": True},
            {"args": ["3-598-21508-9"], "expect": False},
            {"args": ["3598215088"], "expect": True},
            {"args": ["359821507X"], "expect": True},
            {"args": ["359821507x"], "expect": True},
            {"args": ["359821507A"], "expect": False},
            {"args": ["359821508"], "expect": False},
        ],
        "hint": "Normalize: remove hyphens; last char X/x=10; checksum mod 11."
    },

    # 02 — Run-Length Encoding
    {
        "module": "exercises.strings.02-run-length-encode.rle".replace("-", "_"),
        "function": "rle_encode",
        "cases": [
            {"args": ["AAAABBBCCDAA"], "expect": "4A3B2C1D2A"},
            {"args": ["WWWWBWWWW"], "expect": "4W1B4W"},
            {"args": [""], "expect": ""},
            {"args": ["A"], "expect": "1A"},
        ],
        "hint": "Scan once; count contiguous runs."
    },
    {
        "module": "exercises.strings.02-run-length-encode.rle".replace("-", "_"),
        "function": "rle_decode",
        "cases": [
            {"args": ["4A3B2C1D2A"], "expect": "AAAABBBCCDAA"},
            {"args": ["4W1B4W"], "expect": "WWWWBWWWW"},
            {"args": [""], "expect": ""},
            {"args": ["12Z"], "expect": "Z"*12},
        ],
        "hint": "Accumulate digits into a number; repeat next char."
    },

    # 03 — Caesar Cipher
    {
        "module": "exercises.strings.03-caesar-cipher.caesar".replace("-", "_"),
        "function": "encrypt",
        "cases": [
            {"args": ["Hello, World!", 5], "expect": "Mjqqt, Btwqi!"},
            {"args": ["Zz", 1], "expect": "Aa"},
            {"args": ["Hello", 31], "expect": "Mjqqt"},
        ],
        "hint": "Use ord/chr; modulo 26; preserve case."
    },
    {
        "module": "exercises.strings.03-caesar-cipher.caesar".replace("-", "_"),
        "function": "decrypt",
        "cases": [
            {"args": ["Mjqqt, Btwqi!", 5], "expect": "Hello, World!"},
            {"args": ["Aa", 1], "expect": "Zz"},
        ],
        "hint": "Reverse shift (negate k)."
    },

    # 04 — Word Frequency (optional)
    {
        "module": "exercises.strings.04-word-frequency.freqs".replace("-", "_"),
        "function": "word_freqs",
        "cases": [
            {"args": ["A man, a plan, a canal — Panama!"], "expect": {"a":3,"man":1,"plan":1,"canal":1,"panama":1}},
        ],
        "hint": "Lowercase; letters/digits/hyphen are word chars; else separators."
    },
    {
        "module": "exercises.strings.04-word-frequency.freqs".replace("-", "_"),
        "function": "top_k",
        "cases": [
            {"args": ["a a a b b c", 2], "expect": [("a",3),("b",2)]},
        ],
        "hint": "Sort by count desc, word asc."
    },

    # 05 — Anagram Buckets (optional)
    {
        "module": "exercises.strings.05-anagram-buckets.anagrams".replace("-", "_"),
        "function": "group_anagrams",
        "cases": [
            {"args": [["eat","tea","tan","ate","nat","bat"]], "expect": [["ate","eat","tea"],["nat","tan"],["bat"]]},
        ],
        "hint": "Signature = sorted letters; group in dict; sort groups."
    },

    # 06 — Palindrome Phrase
    {
        "module": "exercises.strings.06-palindrome-phrase.palindrome".replace("-", "_"),
        "function": "is_palindrome_phrase",
        "cases": [
            {"args": ["A man, a plan, a canal: Panama"], "expect": True},
            {"args": ["No 'x' in Nixon"], "expect": True},
            {"args": ["abc"], "expect": False},
            {"args": [""], "expect": True},
        ],
        "hint": "Filter alphanumerics + lower; compare to reverse or two pointers."
    },

    # 99 — Slugify (optional)
    {
        "module": "exercises.strings.99-stretch-slugify.slugify".replace("-", "_"),
        "function": "slugify",
        "cases": [
            {"args": ["Hello, World!  Python > JS?"], "expect": "hello-world-python-js"},
            {"args": ["--Already--Sluggy--"], "expect": "already-sluggy"},
        ],
        "hint": "Collect alphanumeric tokens; join with single '-'."
    },
]

# JS check-in (parsed by runner as a file read)
CHECKINS = [
    {
        "file": "exercises/checkin.js",
        "question": "In one sentence, describe your plan for reading a tricky string problem before coding (≥ 20 chars).",
        "min_chars": 20
    }
]

ASSIGNMENT_ID = "strings-lesson-v2"
