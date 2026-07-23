import streamlit as st

st.set_page_config(
    page_title="Smart Budget Planner",
    page_icon="💰",
    layout="wide"
)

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

question = st.text_input(
    "Example: How can I save money every month?"
)

if st.button("Ask AI"):
    if question.strip() == "":
        st.warning("Please enter your question.")
    else:
        st.success("Your question has been received.")
        st.write("Question:")
        st.write(question)