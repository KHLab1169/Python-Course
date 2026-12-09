story = {
    "situation": "Regression testing took two testers three days before every release.",
    "task": "Cut it to under a day without losing coverage of the risky flows.",
    "action": ["Ranked 300 manual cases by risk and frequency",
               "Automated the top 40 as API and browser tests in CI",
               "Kept exploratory sessions for new features"],
    "result": "Regression went from 3 days to half a day; releases moved from monthly to every two weeks.",
}
words = sum(len(str(v).split()) for v in story.values())
print(f"about {words} words, roughly {words / 130:.1f} minutes spoken")
for part in ("situation", "task", "action", "result"):
    value = story[part]
    lines = value if isinstance(value, list) else [value]
    print(f"{part.upper():9} " + "\n          ".join(lines))
has_number = any(ch.isdigit() for ch in story["result"])
print("result has a number:", has_number)