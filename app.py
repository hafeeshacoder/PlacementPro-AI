import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Placement AI Chatbot",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f8f5ff;
}

.title {
    font-size: 45px;
    font-weight: bold;
    color: #6a0dad;
    text-align: center;
}

.subtitle {
    font-size: 22px;
    text-align: center;
    color: #555;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    margin: 10px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
}

.card h3 {
    color: #6a0dad;
}

</style>
""", unsafe_allow_html=True)


# Header Section
st.markdown(
    '<p class="title">🎓 Placement AI Chatbot</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your Personal AI Assistant for Placement Preparation</p>',
    unsafe_allow_html=True
)


st.write("---")


# Welcome message
st.markdown("""
<div class="card">

<h3>🚀 Welcome!</h3>

<p>
Placement AI Chatbot helps students prepare for technical interviews,
aptitude tests, and HR rounds using Artificial Intelligence.
</p>

</div>
""", unsafe_allow_html=True)


# Features
st.subheader("✨ Features")


col1, col2, col3 = st.columns(3)


with col1:
    st.markdown("""
    <div class="card">

    <h3>💬 AI Chat Assistant</h3>

    Ask questions about:
    <ul>
    <li>Programming</li>
    <li>Aptitude</li>
    <li>Interview Preparation</li>
    <li>Career Guidance</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)


with col2:
    st.markdown("""
    <div class="card">

    <h3>🧮 Aptitude Practice</h3>

    Practice:
    <ul>
    <li>Quantitative Ability</li>
    <li>Logical Reasoning</li>
    <li>Verbal Ability</li>
    <li>Placement Questions</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)



with col3:
    st.markdown("""
    <div class="card">

    <h3>💻 Coding Preparation</h3>

    Prepare:
    <ul>
    <li>Python</li>
    <li>Java</li>
    <li>DSA</li>
    <li>Programming Problems</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)


st.write("---")


# How to use
st.subheader("📌 How to Use")

steps = [
    "Select a module from the sidebar",
    "Practice aptitude and coding questions",
    "Ask doubts to the AI assistant",
    "Improve your placement skills"
]


for i, step in enumerate(steps, start=1):
    st.write(f"{i}. {step}")


st.write("---")


# Footer
st.markdown("""
<center>

<p>
🚀 Dream big, prepare smart, and turn your placement goals into reality with AI
</p>

</center>
""", unsafe_allow_html=True)