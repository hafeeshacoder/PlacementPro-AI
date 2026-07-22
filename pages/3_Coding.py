import streamlit as st
from utils.ai import ask_ai


st.set_page_config(
    page_title="Coding Practice",
    page_icon="💻"
)


st.title("💻 AI Coding Trainer")


language = st.selectbox(
    "Programming Language",
    [
        "Python",
        "Java",
        "C++",
        "SQL"
    ]
)


topic = st.selectbox(
    "Topic",
    [
        "Arrays",
        "Strings",
        "Linked List",
        "Stack",
        "Queue",
        "Sorting",
        "Searching",
        "Database"
    ]
)


difficulty = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)


if st.button("Generate Coding Problem"):


    prompt=f"""

You are a coding interview expert.

Generate a {difficulty} level coding problem.

Language:
{language}

Topic:
{topic}


Include:

1. Problem statement

2. Input format

3. Output format

4. Constraints

5. Sample Input

6. Sample Output

7. Explanation

8. Complete solution code


Suitable for placement interviews.

"""


    response = ask_ai(prompt)


    st.write(response)