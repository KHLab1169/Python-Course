s = int(input())
if s < 0 or s > 100:
    print("invalid")
elif s > 90:
    print("A")
elif s > 80:
    print("B")
elif s > 70:
    print("C")
elif s > 60:
    print("D")
else:
    print("F")
