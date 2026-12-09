def word_report(text):
    counts = {}
    for word in text.lower().split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    report = ""
    for word in sorted(counts):
        report = report + word + ": " + str(counts[word]) + "\n"
    return report.strip()
