import inspect

def overtime_pay(hours, rate, *, threshold=40, multiplier=1.5):
    """Pay for a week, with overtime above a threshold.

    Args:
        hours: hours worked in the week.
        rate: pay per normal hour, in cents.
        threshold: hours paid at the normal rate.
        multiplier: factor for hours above the threshold.

    Returns:
        Total pay in cents.
    """
    extra = max(0, hours - threshold)
    return round((hours - extra) * rate + extra * rate * multiplier)

doc = inspect.getdoc(overtime_pay)
print(doc.splitlines()[0])
print("signature:", inspect.signature(overtime_pay))
for name in inspect.signature(overtime_pay).parameters:
    print(f"  {name:10} documented: {name + ':' in doc}")
print(overtime_pay(45, 2000))