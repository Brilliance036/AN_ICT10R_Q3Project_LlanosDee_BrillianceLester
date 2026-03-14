from pyscript import document
import random

def plycount(event=None):
    names = ["Evan", "Dania", "Mertina", "Ayumi","Marko", "Jean Y.", "Peter", "Unai", "Vlan", "Eeman", "Kes", "Mathew", "Sam", "Han", "Eileen", "Gub", "Rustin", "Yeshuell", "Ryan", "Alysia", "Kobe", "Charina", "Zoe", "Cass", "Carl", "Yhan", "Dale", "Lara", "Riz", "Alex A."]
    players = random.sample(names, 4)
    playerlist = document.getElementById("determination")
    document.getElementById("determination").innerHTML = ""
    for p in players:
        document.getElementById("determination").innerHTML += f"<li>{p}</li>"