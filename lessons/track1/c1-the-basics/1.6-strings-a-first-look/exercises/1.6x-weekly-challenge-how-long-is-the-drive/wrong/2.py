distance = int(input())
speed = int(input())
minutes = distance * 60 // speed
print(minutes // 60, "h", minutes // 60 % 60, "min")
