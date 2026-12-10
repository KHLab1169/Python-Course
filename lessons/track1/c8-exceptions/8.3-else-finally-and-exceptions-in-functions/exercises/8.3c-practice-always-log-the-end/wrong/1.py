def process(items, log):
    log.append("start")
    total = sum(items)
    log.append(f"total {total}")
    log.append("end")
    return total
