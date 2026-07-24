from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from agents.budget_agent import classify_query
from agents.calculator_agent import calculate_budget
from agents.advisor_agent import give_advice
from agents.rag_agent import get_answer

st.set_page_config(
    page_title="Smart Budget Planner",
    page_icon="💰",
    layout="wide"
)

# ==========================
# Session State
# ==========================

if "budget" not in st.session_state:
    st.session_state.budget = None

if "category" not in st.session_state:
    st.session_state.category = None

if "advice" not in st.session_state:
    st.session_state.advice = None

if "question" not in st.session_state:
    st.session_state.question = ""

# ==========================
# UI
# ==========================

st.title("💰 Smart Budget Planner")

st.markdown("""
Welcome! This AI assistant helps you:

- 💵 Create a monthly budget
- 💸 Reduce unnecessary expenses
- 📈 Improve your savings
- 🎯 Reach financial goals
""")

st.divider()

st.subheader("Ask your budget question")

# ==========================
# Question Form
# ==========================

with st.form("budget_form"):

    question = st.text_input(
        "Example: How can I save money every month?"
    )

    submit = st.form_submit_button("Ask AI")

if submit:

    if question.strip() == "":
        st.warning("Please enter your question.")

    else:

        st.session_state.question = question

        category = classify_query(question)

        budget = calculate_budget(question)

        st.session_state.category = category
        st.session_state.budget = budget

        if budget:
            st.session_state.advice = give_advice(question, budget)

# ==========================
# Display Budget
# ==========================

if st.session_state.budget:

    budget = st.session_state.budget

    st.subheader("📌 Planner Agent")
    st.write(st.session_state.category)

    st.subheader("📊 Budget Plan")

    st.write(f"Salary : Rs. {budget['salary']:,.0f}")
    st.write(f"Needs : Rs. {budget['needs']:,.0f}")
    st.write(f"Wants : Rs. {budget['wants']:,.0f}")
    st.write(f"Savings : Rs. {budget['savings']:,.0f}")

    # ==========================
    # Expense Tracker
    # ==========================

    st.subheader("📝 Expense Tracker")

    rent = st.number_input("Rent", min_value=0, value=0)
    food = st.number_input("Food", min_value=0, value=0)
    transport = st.number_input("Transport", min_value=0, value=0)

    if st.button("📊 Calculate Expenses"):

        total_expenses = rent + food + transport
        remaining = budget["needs"] - total_expenses

        st.session_state.advice = give_advice(
            st.session_state.question,
            budget,
            total_expenses,
            remaining
    )
     

        st.subheader("📈 Budget Summary")

        st.write(f"Total Expenses : Rs. {total_expenses:,.0f}")
        st.write(f"Remaining Needs Budget : Rs. {remaining:,.0f}")

        if remaining >= 0:

            st.success("✅ Great! You are within your Needs budget.")

            st.info(
                f"""
You spent **Rs. {total_expenses:,.0f}** on essential expenses.

You still have **Rs. {remaining:,.0f}** remaining in your Needs budget.

💡 This means your spending is well managed. You can keep the remaining amount for emergencies or transfer it to your savings.
"""
            )

        else:

            exceeded = abs(remaining)

            st.error("❌ Budget Limit Exceeded")

            st.write(f"💰 Budget for Needs : Rs. {budget['needs']:,.0f}")
            st.write(f"💸 Total Expenses : Rs. {total_expenses:,.0f}")
            st.write(f"📉 Over Budget : Rs. {exceeded:,.0f}")

            st.warning(
                f"""
### Suggestions

• Reduce your monthly expenses by **Rs. {exceeded:,.0f}**

• Try to reduce food expenses.

• Reduce transport costs.

• Avoid unnecessary spending.

• Stay within your allocated Needs budget next month.
"""
            )

    # ==========================
    # Advisor
    # ==========================

    st.subheader("💡 Financial Advisor")
    st.write(st.session_state.advice)

# ==========================
# RAG
# ==========================

if (
    st.session_state.category
    and st.session_state.category != "budget"
):

    answer, results = get_answer(st.session_state.question)

    st.subheader("🤖 AI Answer")
    st.write(answer)

    st.subheader("📚 Sources")

    shown = set()

    for doc, score in results:

        source = doc.metadata.get("source", "Unknown")

        if source not in shown:
            st.write(source)
            shown.add(source)