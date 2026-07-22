import streamlit as st
from utils.ai import ask_ai


st.set_page_config(
    page_title="AI Chat",
    page_icon="🤖"
)


st.title("🤖 Placement AI Assistant")


user_question = st.text_area(
    "Ask your placement related question"
)


if st.button("Ask AI"):

    if user_question:

        prompt = f"""
You are an expert placement trainer.

Answer the student's question clearly.

Question:
{user_question}

Give:
- Simple explanation
- Examples
- Placement tips
"""

        response = ask_ai(prompt)

        st.write(response)

    else:
        st.warning("Please enter a question")
