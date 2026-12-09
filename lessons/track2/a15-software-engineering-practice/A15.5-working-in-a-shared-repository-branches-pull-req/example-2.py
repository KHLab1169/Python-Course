comments = [
    ("This is wrong.", None),
    ("blocking: split_tips() raises ZeroDivisionError when hours is all zeros; "
     "return [] or raise ValueError.", "blocking"),
    ("suggestion: 'h' and 't' would read better as 'hours' and 'total_cents'.", "suggestion"),
    ("question: is rounding down intended here? A docstring line would help.", "question"),
    ("nit: extra blank line.", "nit"),
    ("Nice: pure function, easy to test.", "praise"),
]

def score(text, label):
    points = 0
    points += 1 if label else 0                                  # says how serious it is
    points += 1 if len(text.split()) >= 6 else 0                 # specific enough to act on
    points += 1 if any(w in text for w in ("return", "raise", "would", "A ", "when")) else 0   # what or why
    return points

for text, label in comments:
    print(score(text, label), "|", text[:62])