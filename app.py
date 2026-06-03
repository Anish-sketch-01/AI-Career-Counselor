import streamlit as st
from career_bot import retrieve

st.set_page_config(
    page_title="AI Career Counselor",
    layout="wide"
)

st.title(
    "Welcome to the,"
    "AI Career Counselor"
    
)

st.write(
    "Get career guidance based on Scholarships,"
    "Skill Development Programs, Alumni, and Job Suggestions."
)

name = st.text_input(
    "Your Name"
)

education = st.selectbox(
    "Your current Education Level",
    [
        "Class 10",
        "Class 12",
        "Diploma",
        "Graduate"
    ]
)

interest = st.text_input(
    "Your Interest"
)

question = st.text_area(
    "Ask Career Question"
)

if st.button(
    "Get Career " \
    "Guidance"
):

    if question == "":

        st.warning(
            "Please enter a question"
        )

    else:

        result = retrieve(question)

        st.success(
            "Guidance Generated"
        )

        st.subheader(
            "Career Recommendations"
        )

        st.write(result)