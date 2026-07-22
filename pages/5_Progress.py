import streamlit as st
from utils.ai import ask_ai


st.set_page_config(
    page_title="Progress",
    page_icon="📊"
)


st.title("📊 AI Progress Analyzer")


aptitude = st.slider(
    "Aptitude Score %",
    0,
    100,
    50
)


coding = st.slider(
    "Coding Score %",
    0,
    100,
    50
)


interview = st.slider(
    "Interview Score %",
    0,
    100,
    50
)



if st.button("Analyze Progress"):


    prompt=f"""

Analyze this placement preparation progress.

Aptitude:
{aptitude}%

Coding:
{coding}%

Interview:
{interview}%


Give:

1. Overall performance

2. Strengths

3. Weak areas

4. 30 day improvement plan

"""


    result=ask_ai(prompt)


    st.write(result)