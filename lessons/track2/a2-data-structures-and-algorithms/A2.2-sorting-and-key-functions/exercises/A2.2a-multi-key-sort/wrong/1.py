employees = [
    {"name": "Ada", "dept": "Eng", "salary": 120_000},
    {"name": "Bo", "dept": "Sales", "salary": 70_000},
    {"name": "Cy", "dept": "Eng", "salary": 135_000},
    {"name": "Di", "dept": "Ops", "salary": 80_000},
    {"name": "Ed", "dept": "Sales", "salary": 95_000},
]


def rank(staff):
    return sorted(staff, key=lambda e: (e["dept"], e["salary"]), reverse=True)


if __name__ == "__main__":
    ranked = rank(employees)
    for e in ranked:
        print(f"{e['dept']:<6} {e['name']:<4} {e['salary']:>8,}")
    assert [e["name"] for e in ranked] == ["Cy", "Ada", "Di", "Ed", "Bo"]
