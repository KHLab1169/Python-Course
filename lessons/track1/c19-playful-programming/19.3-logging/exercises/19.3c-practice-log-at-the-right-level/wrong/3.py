def process(orders, log):
    total = 0
    for item, quantity, price in orders:
        if quantity == 0:
            log.warning("%s: quantity 0, skipped", item)
        elif quantity < 0:
            log.error("%s: negative quantity %d", item, quantity)
        else:
            line = quantity * price
            total += line
            log.info("%s x %d = %d", item, quantity, line)
    log.info("processed %d orders, total %d", len(orders), total)
    return total
