from ai.ollama_client import generate_text

def generate_resume(data):

    prompt = f"""
Generate a professional resume.

Name: {data['name']}
Email: {data['email']}
Skills: {data['skills']}
Projects: {data['projects']}
Education: {data['education']}
"""

    return generate_text(prompt)