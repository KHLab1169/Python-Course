def shared_users(today, yesterday):
    """Sorted users present in both lists, each once."""
    return sorted(set(today) & set(yesterday))
