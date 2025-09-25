from js import document

def calculate_total(event):
    prices = {
        "item1": 150,
        "item2": 135,
        "item3": 135,
        "item4": 110,
        "item5": 110,
        "item6": 130,
    }
    total = 0
    for item_id, price in prices.items():
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            total += price

    total_display = document.getElementById("totalPrice")
    total_display.innerText = f"{total:.2f}"

button = document.getElementById("calcBtn")
button.addEventListener("click", calculate_total)

