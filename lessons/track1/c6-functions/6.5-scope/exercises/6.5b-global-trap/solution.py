score = 0

def add_points_broken(points):
    # Assigning to score makes it local to this function, so reading it first fails
    score = score + points
    return score

# add_points_broken(10)   # uncomment to see: UnboundLocalError

# Fixed: pass the current value in and return the new one
def add_points(current, points):
    return current + points

score = add_points(score, 10)
score = add_points(score, 5)
print('score is now', score)
