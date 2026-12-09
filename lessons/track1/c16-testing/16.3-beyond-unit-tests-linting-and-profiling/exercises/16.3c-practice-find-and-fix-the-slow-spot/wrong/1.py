def shared_users(today, yesterday):
    return sorted(u for u in set(today) if u in yesterday)
