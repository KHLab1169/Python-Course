from collections import defaultdict


def group_by_letter(words):
    """Group words by lower-case first letter, each group sorted case-insensitively."""
    groups = defaultdict(list)
    for word in words:
        if word:
            groups[word[0].lower()].append(word)
    return {letter: sorted(groups[letter], key=str.lower) for letter in sorted(groups)}
