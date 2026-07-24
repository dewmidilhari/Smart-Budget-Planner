from dotenv import load_dotenv

from agents.budget_agent import classify_query
from agents.rag_agent import get_answer
from agents.calculator_agent import calculate_budget
from agents.advisor_agent import give_advice

load_dotenv()

print("Smart Budget Planner Ready!\n")

while True:
    query = input("\nAsk a question (or type exit): ")

    if query.lower() == "exit":
        break

    # Agent 1 - Planner
    category = classify_query(query)
    print(f"\nPlanner Agent selected category: {category}")

    # Agent 2 - Calculator
    budget = calculate_budget(query)

    if budget:
        print("\n📊 Budget Plan")
        print("-" * 40)
        print(f"Salary  : Rs. {budget['salary']:,.0f}")
        print(f"Needs   : Rs. {budget['needs']:,.0f}")
        print(f"Wants   : Rs. {budget['wants']:,.0f}")
        print(f"Savings : Rs. {budget['savings']:,.0f}")

    # Agent 3 - Advisor
    advice = give_advice(query, budget)

    print("\nFinancial Advisor")
    print("-" * 40)
    print(advice)

    # Agent 4 - RAG
    answer, results = get_answer(query)

    print("\n" + "=" * 80)
    print("AI ANSWER")
    print("=" * 80)
    print(answer)

    print("\nSources:")
    shown = set()

    for doc, score in results:
        source = doc.metadata.get("source", "Unknown")

        if source not in shown:
            print("-", source)
            shown.add(source)