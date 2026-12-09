#Lakshmi 4ps25ec064 
#mymodule_lakshmi.py
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Lakshmi - Profile</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main class="profile-card">
        <h1>Lakshmi.M</h1>
        <p class="student-id">USN: 4PS25EC064</p>
        <p>I am an electronics student interested in coding, Git, and web development.</p>

        <section>
            <h2>Skills</h2>
            <ul>
                <li>HTML and CSS</li>
                <li>Python</li>
                <li>Git and GitHub</li>
            </ul>
        </section>

        <a class="button" href="mailto:lakshmi@example.com">Contact Me</a>
    </main>
</body>
</html>
* {
    box-sizing: border-box;
}

body {
    min-height: 100vh;
    margin: 0;
    display: grid;
    place-items: center;
    background: #eef3ff;
    font-family: Arial, sans-serif;
}

.profile-card {
    width: min(90%, 420px);
    padding: 32px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
    text-align: center;
}

h1 {
    margin-bottom: 8px;
    color: #264653;
}

.student-id {
    color: #607080;
    font-weight: bold;
}

ul {
    padding: 0;
    list-style: none;
}

li {
    margin: 8px 0;
}

.button {
    display: inline-block;
    margin-top: 16px;
    padding: 10px 18px;
    color: white;
    background: #3a86ff;
    border-radius: 6px;
    text-decoration: none;
}