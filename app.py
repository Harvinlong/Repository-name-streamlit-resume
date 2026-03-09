import streamlit as st
import pandas as pd

st.title("Hanwen Long - Interactive Resume")

st.header("About Me")
st.write("I am a student interested in data science, finance, and technology.")

# Interactive widget 1
career_interest = st.selectbox(
    "Select my career interest:",
    ["Data Science", "Finance", "AI", "Product Management"]
)

st.write("Current interest:", career_interest)

# Interactive widget 2
experience_years = st.slider(
    "Years of programming experience",
    0, 10, 3
)

st.write("Experience level:", experience_years, "years")

# Interactive widget 3
show_projects = st.checkbox("Show my projects")

if show_projects:
    st.write("Project: AI Music Collaboration Platform")

# Table
st.header("Skills")

skills = pd.DataFrame({
    "Skill": ["Python", "SQL", "Machine Learning", "Data Analysis"],
    "Level": [8, 7, 6, 8]
})

st.table(skills)

# Chart
st.header("Skill Proficiency")

st.bar_chart(skills.set_index("Skill"))