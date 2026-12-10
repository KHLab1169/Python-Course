def shared_users(today, yesterday):
    seen = set(yesterday)
    return sorted(u for u in today if u in seen)
