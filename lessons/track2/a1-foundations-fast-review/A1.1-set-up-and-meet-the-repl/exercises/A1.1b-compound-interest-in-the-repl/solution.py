# In the REPL:
# >>> 1000 * (1 + 0.05 / 12) ** (12 * 10)
# 1647.00949769028
#
# interest.py -- run with:  python interest.py 1000 5 10
import sys


def balance(principal, annual_rate_pct, years, periods_per_year=12):
    rate = annual_rate_pct / 100 / periods_per_year
    return principal * (1 + rate) ** (periods_per_year * years)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        principal = float(sys.argv[1])
        rate = float(sys.argv[2])
        years = float(sys.argv[3])
    else:
        print("usage: python interest.py PRINCIPAL RATE_PERCENT YEARS (showing an example)")
        principal, rate, years = 1000, 5, 10
    result = balance(principal, rate, years)
    print(f"{principal:.2f} at {rate}% for {years} years, compounded monthly: {result:.2f}")
    assert round(balance(1000, 5, 10), 2) == 1647.01