def first_bad(versions, is_bad):
    """Return the first version for which is_bad(version) is True, or None.

    versions go from oldest to newest; once one is bad, every later one is bad too.
    """
    lo, hi = 0, len(versions)
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(versions[mid]):
            hi = mid
            if mid and not is_bad(versions[mid - 1]):
                return versions[mid]
        else:
            lo = mid + 1
    return versions[lo] if lo < len(versions) else None
