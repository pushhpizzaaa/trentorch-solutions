from typing import Any


def is_truthy(value: Any) -> bool:
    """
    Return the truthiness of `value` exactly as Python's own
    rules would determine it (equivalent to bool(value), but
    implement the logic explicitly rather than calling bool()
    directly, handle None, numbers, strings, lists, tuples,
    dicts, and sets).
    """
    # if False:
    #     return "not truthy"
    # elif None:
    #     return "not truthy"
    # elif 0 or 0.0:
    #     return "not truthy"
    # elif [] or () or {}:
    #     return "not truthy"
    # elif set():
    #     return "not truthy"
    # else:
    #     return "truthy"
    # pass
    
    if value is None:
        return False

    elif isinstance(value, (int, float, complex)):
        return value != 0

    elif isinstance(value, str):
        return len(value) > 0

    elif isinstance(value, (list, tuple, dict, set)):
        return len(value) > 0

    else:
        return True


def first_truthy(values: list) -> Any | None:
    """
    Return the first value in `values` that is truthy. If no
    value in the list is truthy, return None.
    Do not use Python's built-in `any()`, implement the scan
    explicitly using is_truthy-style checks.
    """
    # if values[0] == False:
    #     return "not truthy"
    # elif values[0] == None:
    #     return "not truthy"
    # elif values[0] == 0 or values[0] == 0.0:
    #     return "not truthy"
    # elif values[0] == [] or values[0] == () or values[0] == {}:
    #     return "not truthy"
    # elif values[0] == set():
    #     return "not truthy"
    # else:
    #     return "truthy"
    # pass

    for value in values:
        if is_truthy(value):
            return value

    return None
