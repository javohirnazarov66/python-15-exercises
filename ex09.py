menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3}

def bill(menu, order):
    subtotal = 0
    for item, quantity in order.items():
        if item not in menu:
            print(f"Sorry, {item} is not on the menu.")
            continue
        item_total = menu[item] * quantity
        subtotal += item_total
        print(f"{item} x{quantity} = {item_total}")
    service = subtotal * 0.10
    total = subtotal + service
    print(f"Subtotal: {subtotal:.0f}")
    print(f"Service 10%: {service:.0f}")
    print(f"TOTAL: {total:.0f} so'm")

bill(menu, order)
