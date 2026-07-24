from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def give_advice(query, budget, total_expenses=None, remaining=None):

    prompt = f"""
You are a smart financial advisor.

The user's monthly salary is Rs. {budget['salary']}.

Budget Allocation:
- Needs: Rs. {budget['needs']}
- Wants: Rs. {budget['wants']}
- Savings: Rs. {budget['savings']}
"""

    if total_expenses is not None:
        prompt += f"""
Actual Expenses:
- Total Needs Expenses: Rs. {total_expenses}
- Remaining Needs Budget: Rs. {remaining}
"""

    prompt += f"""

User Question:
{query}

Instructions:
- Give practical financial advice.
- Use simple English.
- Return exactly 5 bullet points.

If the user is within the budget:
- Praise the user.
- Suggest saving the remaining money.
- Encourage building an emergency fund.

If the user exceeded the budget:
- Mention how much they exceeded.
- Suggest reducing food or transport expenses.
- Encourage staying within the budget next month.
"""

    response = llm.invoke(prompt)
    return response.content