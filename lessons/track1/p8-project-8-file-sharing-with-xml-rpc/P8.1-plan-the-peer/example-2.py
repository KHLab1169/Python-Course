peers = {
    "A": {"files": [], "friends": ["B", "C"]},
    "B": {"files": ["recipes.txt"], "friends": ["A", "C"]},
    "C": {"files": ["song.mp3"], "friends": ["A", "B", "D"]},
    "D": {"files": ["map.png"], "friends": ["C"]},
}

def query(peer, name, history=()):
    history = history + (peer,)
    if name in peers[peer]["files"]:
        return peer, history
    for friend in peers[peer]["friends"]:
        if friend not in history and len(history) < 4:
            found = query(friend, name, history)
            if found:
                return found
    return None

print(query("A", "map.png"))
print(query("A", "recipes.txt"))
print(query("A", "missing.doc"))