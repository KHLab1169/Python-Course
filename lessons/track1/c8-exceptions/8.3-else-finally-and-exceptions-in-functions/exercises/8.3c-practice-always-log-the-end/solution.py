def process(items, log):
    """Sum items, logging start, the total on success, and always end."""
    log.append("start")
    try:
        total = 0
        for item in items:
            total += item
    except TypeError:
        raise
    else:
        log.append(f"total {total}")
        return total
    finally:
        log.append("end")
