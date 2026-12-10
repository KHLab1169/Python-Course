texts = ["42", "-7", "3.5", "٣", " 8 ", "abc"]

print("isdigit check (look first):")
for t in texts:
    print(f"  {t!r:>6} ->", int(t) if t.isdigit() else "rejected")

print("try int() (ask forgiveness):")
for t in texts:
    try:
        print(f"  {t!r:>6} ->", int(t))
    except ValueError:
        print(f"  {t!r:>6} -> rejected")