from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    fname = document.querySelector("#Fulname").value
    age = document.querySelector("#Age").value
    schooloruni = document.querySelector("#School_Uni").value

    # Clear the output div first
    document.querySelector("#genprofile").innerText = ""

    # Multiline message using input values
    message = f"""ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧ Student Profile
    Name: {fname}
    Age: {age}
    School: {schooloruni}

    •⩊•  To sum it all up...{fname} is {age} years old and is currently struggling at {schooloruni}. Although many times they feel like giving up, they still push through because they know that life will get better, somehow. Be like {fname} (˶ᵔ ᵕ ᵔ˶) ‹𝟹.
    """

    display(message, target="genprofile")