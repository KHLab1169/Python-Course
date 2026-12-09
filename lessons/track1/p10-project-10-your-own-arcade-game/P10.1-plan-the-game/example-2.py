def update(state, keys, width=480, size=40, speed=4):
    """Move the player one frame; keys is the set of held arrow keys."""
    dx = ("right" in keys) - ("left" in keys)
    state["x"] = max(0, min(state["x"] + dx * speed, width - size))
    state["frame"] += 1
    return state

state = {"x": 220, "frame": 0}
for _ in range(10):
    update(state, {"right"})
print(state)
for _ in range(200):
    update(state, {"right"})
print(state, "- stopped at the right edge")
update(state, {"left", "right"})
print(state["x"], "- both keys cancel out")