contract = {"id": int, "title": str, "done": bool, "due": (str, type(None))}


def check_response(status, body, expected_status=201):
    problems = []
    if status != expected_status:
        problems.append(f"status {status}, expected {expected_status}")
    for field, kinds in contract.items():
        if field not in body:
            problems.append(f"missing field '{field}'")
        elif not isinstance(body[field], kinds):
            problems.append(f"'{field}' is {type(body[field]).__name__}")
    extra = set(body) - set(contract)
    if extra:
        problems.append(f"unexpected fields {sorted(extra)}")
    return problems or ["ok"]


print(check_response(201, {"id": 7, "title": "Write tests", "done": False, "due": None}))
print(check_response(200, {"id": "7", "title": "Write tests", "done": False}))
print(check_response(201, {"id": 8, "title": "x", "done": "no", "due": None, "debug": True}))