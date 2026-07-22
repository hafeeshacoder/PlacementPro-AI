import streamlit as st
from utils.ai import ask_ai


st.set_page_config(
    page_title="AI Aptitude",
    page_icon="🧠"
)


st.title("🧠 AI Aptitude Trainer")


topic = st.selectbox(
    "Choose Topic",
    [
        "Number System",
        "Percentage",
        "Profit and Loss",
        "Time and Work",
        "Speed Distance",
        "Probability",
        "Logical Reasoning",
        "Verbal Ability"
    ]
)


level = st.selectbox(
    "Difficulty Level",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)


count = st.slider(
    "Number of Questions",
    1,
    20,
    5
)


if st.button("Generate Aptitude Test"):

    prompt = f"""

You are a placement aptitude expert.

Generate {count} {level} level aptitude questions.

Topic:
{topic}


Format:

Question:

Options:
A)
B)
C)
D)

Correct Answer:

Explanation:

Make questions suitable for software placement exams.

"""


    result = ask_ai(prompt)


    st.subheader("Generated Questions")

    st.write(result)