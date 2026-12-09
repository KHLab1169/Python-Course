for n in (91, 97):
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            print(f"{n} = {d} x {n // d}")
            break
    else:
        print(f"{n} is prime")

colors = ["red", "green", "blue"]
codes = ["#f00", "#0f0", "#00f"]
for i, (color, code) in enumerate(zip(colors, codes), start=1):
    print(i, color, code)

countdown = 3
while countdown:
    print("T-minus", countdown)
    countdown -= 1