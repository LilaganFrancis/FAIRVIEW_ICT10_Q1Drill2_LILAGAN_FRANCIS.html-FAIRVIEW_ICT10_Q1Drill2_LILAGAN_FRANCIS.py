from pyscript import document

def generate_profile(event=None):
    # Get values from input fields
    name = document.getElementById("name").value or "N/A"
    age = document.getElementById("age").value or "N/A"
    school = document.getElementById("school").value or "N/A"

    # Multiline string with escape characters
    profile = f"""Student Profile:
Name:\t{name}
Age:\t{age} years old
School:\t{school}"""

    document.getElementById("result").innerText = profile

    notes = f"""{name} is currently {age} years old and studies at {school}.
This information was gathered through input fields
and displayed using Python code."""

    document.getElementById("notes").innerText = notes
