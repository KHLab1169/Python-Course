def public_names(module):
    """Return the sorted public names of module."""
    if hasattr(module, "__all__"):
        return sorted(module.__all__)
    return sorted(name for name in dir(module) if not name.startswith("_"))
