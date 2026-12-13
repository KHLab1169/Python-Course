def split_bill(bill, tip_pct, people):
    """Return (total_with_tip, share_per_person)."""
    total = bill * (1 + tip_pct / 100)
    return total, total / people


if __name__ == "__main__":
    assert split_bill(100, 20, 4) == (120.0, 30.0)

    bill = float(input("Bill amount: "))
    tip = float(input("Tip percentage: "))
    people = int(input("Number of people: "))
    total, share = split_bill(bill, tip, people)
    print(f"Total with {tip:g}% tip: {total:.2f}")
    print(f"Each of {people} pays: {share:.1f}")
