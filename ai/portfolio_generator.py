def generate_portfolio(data):

    return f"""
<html>
<head>
<title>{data['name']} Portfolio</title>
</head>

<body style="font-family:Arial; padding:40px;">
    <h1>{data['name']}</h1>
    <p><b>Email:</b> {data['email']}</p>

    <h2>Skills</h2>
    <p>{data['skills']}</p>

    <h2>Projects</h2>
    <p>{data['projects']}</p>

    <h2>Education</h2>
    <p>{data['education']}</p>
</body>
</html>
"""