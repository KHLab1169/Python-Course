distance = int(input("Distance (km): "))
speed = int(input("Speed (km/h): "))
minutes = distance * 60 // speed
print(minutes // 60, "h", minutes % 60, "min")
