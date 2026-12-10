def process(items, log):
    log.append("start")
    try:
        total = sum(items)
    except TypeError:
        log.append("end")
        return None
    log.append(f"total {total}")
    log.append("end")
    return total
