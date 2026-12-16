def convert(amount_usd, rate):
    return amount_usd * rate

def convert_back(amount_uzs, rate):
    return amount_uzs / rate

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, amount in customers:
    result = convert(amount, rate)
    print(f"{name}: {amount} USD = {result:.0f} so'm")
