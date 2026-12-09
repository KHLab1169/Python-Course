def process(orders, log):
    """Total of the valid orders, logging each one at a fitting level."""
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
    log.debug("processed %d orders, total %d", len(orders), total)
    return total
