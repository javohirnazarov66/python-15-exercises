stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150}
}

def sell(name, qty):
    if name not in stock:
        print(f"{name} is not in stock")
    elif stock[name]["qty"] < qty:
        print(f"Cannot sell {qty} {name} - only {stock[name]['qty']} left")
    else:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")

def restock(name, qty):
    if name not in stock:
        print(f"{name} is not in stock")
    else:
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")

def report():
    total_value = 0
    print("--- INVENTORY ---")
    for name, item in stock.items():
        quantity = item["qty"]
        price = item["price"]
        if quantity == 0:
            print(f"{name}: OUT OF STOCK")
        else:
            value = price * quantity
            total_value += value
            print(f"{name}: {quantity} pcs x {price} = {value}")
    print(f"Total value: {total_value} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()
