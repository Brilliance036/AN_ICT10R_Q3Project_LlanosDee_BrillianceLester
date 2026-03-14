from pyscript import document

def teamcheck(event=None):
    reg = document.getElementById("reg").value
    if reg == "ja":
        clear = document.getElementById("clear").value
        if clear == "ja1":
            grd = document.getElementById("grd").value
            if grd == "sieben":
                sect = document.getElementById("sect").value
                if sect == "rubin":
                    document.getElementById("determination").innerText = "Welcome to Yellow Tigers!"
                    document.getElementById("teamsimg").src = "yt.webp"
                elif sect == "smaragd":
                    document.getElementById("determination").innerText = "Welcome to Green Hornets!"
                    document.getElementById("teamsimg").src = "gh.webp"
                else:
                    document.getElementById("determination").innerText = "Please input a valid section."
            if grd == "acht":
                sect = document.getElementById("sect").value
                if sect == "rubin":
                    document.getElementById("determination").innerText = "Welcome to Blue Bears!"
                    document.getElementById("teamsimg").src = "bb.webp"
                elif sect == "smaragd":
                    document.getElementById("determination").innerText = "Welcome to Red Bulldogs!"
                    document.getElementById("teamsimg").src = "rb.webp"
                else:
                    document.getElementById("determination").innerText = "Please input a valid section."
            if grd == "neun":
                sect = document.getElementById("sect").value
                if sect == "rubin":
                    document.getElementById("determination").innerText = "Welcome to Blue Bears!"
                    document.getElementById("teamsimg").src = "bb.webp"
                elif sect == "smaragd":
                    document.getElementById("determination").innerText = "Welcome to Red Bulldogs!"
                    document.getElementById("teamsimg").src = "rb.webp"
                else:
                    document.getElementById("determination").innerText = "Please input a valid section."
            if grd == "zehn":
                sect = document.getElementById("sect").value
                if sect == "rubin":
                    document.getElementById("determination").innerText = "Welcome to Yellow Tigers!"
                    document.getElementById("teamsimg").src = "yt.webp"
                elif sect == "smaragd":
                    document.getElementById("determination").innerText = "Welcome to Green Hornets!"
                    document.getElementById("teamsimg").src = "gh.webp"
                else:
                    document.getElementById("determination").innerText = "Please input a valid section."
        else:
            document.getElementById("determination").innerText = "Please secure a clinic clearance"
    else:
        document.getElementById("determination").innerText = "Please register First"