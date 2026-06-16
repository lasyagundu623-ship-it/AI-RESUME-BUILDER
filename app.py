import streamlit as st

from ai.resume_generator import generate_resume
from ai.cover_letter import generate_cover_letter

from utils.pdf_generator import create_pdf

st.set_page_config(page_title="AI Resume Builder", layout="centered")

st.title("🚀 AI Resume Builder (Ollama + ML)")

name = st.text_input("Full Name")
email = st.text_input("Email")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
education = st.text_area("Education")
role = st.text_input("Target Role")

# RESUME
if st.button("Generate Resume"):

    data = {
        "name": name,
        "email": email,
        "skills": skills,
        "projects": projects,
        "education": education
    }

    resume = generate_resume(data)

    st.subheader("Resume")
    st.text_area("", resume, height=300)

 

    create_pdf(resume, "output/resume.pdf")

    with open("output/resume.pdf", "rb") as f:
        st.download_button("Download Resume", f, "resume.pdf")


# COVER LETTER
if st.button("Generate Cover Letter"):

    cover_letter = generate_cover_letter(name, role, skills, projects)

    st.subheader("Cover Letter")
    st.text_area("", cover_letter, height=300)

    create_pdf(cover_letter, "output/cover_letter.pdf")

    with open("output/cover_letter.pdf", "rb") as f:
        st.download_button("Download Cover Letter", f, "cover_letter.pdf")