import re

def calculate_budget(query):
    # Find salary in the user's question
    match = re.search(r'(\d[\d,]*)', query)

    if not match:
        return None

    salary = int(match.group(1).replace(",", ""))

    needs = salary * 0.50
    wants = salary * 0.30
    savings = salary * 0.20

    return {
        "salary": salary,
        "needs": needs,
        "wants": wants,
        "savings": savings
    }