def classify_query(query):
    query = query.lower()

    budget_keywords = [
    "budget",
    "buget",
    "budjet",
    "buject",
    "bujecte",
    "salary",
    "salay",
    "salery",
    "income",
    "monthly salary",
    "monthly income",
    "divide",
    "budget plan",
    "financial plan",
    "expense",
    "expenses",
    "spending",
    "money management",
    "needs",
    "wants",
    "savings",
    "save money",
    "how should i divide",
    "how to divide",
    "my salary",
    "my income",
    "allocate",
    "allocation"
]

    saving_keywords = [
        "save",
        "saving",
        "emergency fund",
        "emergency savings"
    ]

    debt_keywords = [
        "debt",
        "loan",
        "credit card",
        "borrow"
    ]

    investing_keywords = [
        "invest",
        "investment",
        "stock",
        "mutual fund",
        "share"
    ]

    literacy_keywords = [
        "financial literacy",
        "financial education",
        "finance basics"
    ]

    if any(word in query for word in budget_keywords):
        return "budget"

    elif any(word in query for word in saving_keywords):
        return "saving"

    elif any(word in query for word in debt_keywords):
        return "debt_credit"

    elif any(word in query for word in investing_keywords):
        return "investing"

    elif any(word in query for word in literacy_keywords):
        return "financial_literacy"

    else:
        return "general"