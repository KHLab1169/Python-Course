def anagram_groups(words):
    groups = {}
    for word in words:
        key = "".join(sorted(word.lower()))
        groups.setdefault(key, []).append(word)
    result = []
    for group in groups.values():
        if len(group) > 1:
            result.append(group)
    return result


if __name__ == "__main__":
    words = ["listen", "silent", "enlist", "google", "inlets", "banana", "Tinsel", "stone", "notes", "onset"]
    for group in anagram_groups(words):
        print(", ".join(group))