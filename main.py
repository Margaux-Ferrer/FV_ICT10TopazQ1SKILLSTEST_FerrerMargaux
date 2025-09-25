from js import document

def show_message(event):
    # info
    name = document.getElementById("name").value
    contact = document.getElementById("age").value
    address = document.getElementById("address").value

    # order
    items = ["glaze", "choco", "pink", "matcha"]  
    selected = []
    total = 0

    for i in items:
        checkbox = document.getElementById(i)
        if checkbox and checkbox.checked:
            price = int(checkbox.getAttribute("data-price"))
            total += price
            selected.append(f"{checkbox.value} (₱{price})")

    if selected:
        order_message = "You bought:\n- " + "\n- ".join(selected) + f"\n\nTotal: ₱{total}"
    else:
        order_message = "No items selected"

    # message
    profile_message = f""" Customer Profile
Name: {name}
Contact: {contact}
Address: {address}
"""

    message = profile_message + "\n" + order_message


    document.getElementById("output").innerText = message
