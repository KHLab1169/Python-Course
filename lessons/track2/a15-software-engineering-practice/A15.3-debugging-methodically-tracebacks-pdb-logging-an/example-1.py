def split_bill(total_cents, people):
    share = total_cents // people
    return [share] * people

def check(total, people):
    shares = split_bill(total, people)
    assert sum(shares) == total, f"split_bill({total}, {people}) loses {total - sum(shares)} cent(s): {shares}"
    return shares

for total, people in [(900, 3), (1000, 4), (1000, 3)]:
    try:
        print("ok  ", check(total, people))
    except AssertionError as e:
        print("BUG ", e)

def split_bill_fixed(total_cents, people):
    share, extra = divmod(total_cents, people)
    return [share + (1 if i < extra else 0) for i in range(people)]

print("fixed:", split_bill_fixed(1000, 3), sum(split_bill_fixed(1000, 3)))