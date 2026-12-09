def public_names(module):
    if hasattr(module, "__all__"):
        return module.__all__
    return [n for n in dir(module) if not n.startswith("__")]
