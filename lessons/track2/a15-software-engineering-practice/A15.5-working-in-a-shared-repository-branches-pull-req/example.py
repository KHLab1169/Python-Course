def merge(base, ours, theirs):
    """Merge two edits of the same lines, the way git does, line by line."""
    out = []
    for b, o, t in zip(base, ours, theirs):
        if o == t:
            out.append(o)              # same on both sides (or nobody changed it)
        elif o == b:
            out.append(t)              # only they changed it
        elif t == b:
            out.append(o)              # only we changed it
        else:
            out += ["<<<<<<< ours", o, "=======", t, ">>>>>>> theirs"]
    return out

base   = ["PORT = 8000", "DEBUG = False", "WORKERS = 2"]
ours   = ["PORT = 8000", "DEBUG = True",  "WORKERS = 4"]
theirs = ["PORT = 9090", "DEBUG = False", "WORKERS = 8"]
print("\n".join(merge(base, ours, theirs)))
