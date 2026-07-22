import streamlit as st
from utils.ai import ask_ai


st.set_page_config(
    page_title="Interview Preparation",
    page_icon="🎤"
)


st.title("🎤 AI Interview Coach")


type = st.selectbox(
    "Interview Type",
    [
        "HR Interview",
        "Technical Interview",
        "Behavioral Interview",
        "Company Interview"
    ]
)


if st.button("Generate Interview Question"):


    prompt=f"""

Act as an experienced interviewer.

Interview Type:
{type}


Generate:

1. Interview Question

2. Expected Answer

3. Key points interviewer looks for

4. Common mistakes


Help students prepare for placements.

"""


    result=ask_ai(prompt)


    st.write(result)



answer = st.text_area(
    "Paste your answer for AI review"
)


if st.button("Evaluate Answer"):


    prompt=f"""

You are an interview evaluator.

Review this answer:

{answer}


Give:

Communication score /10

Technical score /10

Strengths

Weaknesses

Improvement suggestions

"""


    feedback=ask_ai(prompt)


    st.write(feedback)