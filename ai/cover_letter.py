from ai.ollama_client import generate_text

def generate_cover_letter(name, role, skills, projects):

    prompt = f"""
Write a professional cover letter.

Name: {name}
Role: {role}
Skills: {skills}
Projects: {projects}
"""

    return generate_text(prompt)