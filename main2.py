from pyscript import document
import re
def pscheck(event=None):
    password = document.getElementById("password").value
    username = document.getElementById("username").value
    document.getElementById("determination").innerText = ""
    if len(password) < 10:
        document.getElementById("determination").innerText = "Password must be at least 10 characters long."
    elif not re.search("[A-Za-z]", password):
        document.getElementById("determination").innerText = "Password must contain at least one letter."
    elif not re.search("[0-9]", password):
        document.getElementById("determination").innerText = "Password must contain at least one number."
    else:
        document.getElementById("determination").innerText = "Account created successfully!"