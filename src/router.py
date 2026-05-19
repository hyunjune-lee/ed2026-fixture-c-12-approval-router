RULES = [{"limit": 100000, "approver": "team-lead"}, {"limit": 500000, "approver": "finance"}]


def route_expense(amount):
    for rule in RULES:
        if amount <= rule["limit"]:
            return rule["approver"]
    return "cfo"
