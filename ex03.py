products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]
total = 0
most_expensive_index = 0
cheap_products = []

for i in range(len(products)):
    print(f"{products[i]} - {prices[i]}")
    total += prices[i]
    if prices[i] > prices[most_expensive_index]:
        most_expensive_index = i
    if prices[i] < 20000:
        cheap_products.append(products[i])

print(f"Total: {total} so'm")
print(f"Most expensive: {products[most_expensive_index]}")
print("Under 20000:", ", ".join(cheap_products))
