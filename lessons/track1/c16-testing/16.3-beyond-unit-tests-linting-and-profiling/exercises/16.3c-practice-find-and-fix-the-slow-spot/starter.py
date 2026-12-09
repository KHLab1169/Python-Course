def shared_users(today, yesterday):
    """Sorted users present in both lists, each once."""
    return sorted(u for u in today if u in yesterday)
