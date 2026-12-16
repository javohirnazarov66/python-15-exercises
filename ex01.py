trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]
balance = 20000
fare = 3400
spent = 0
trip_count = 0

for trip in trips:
    if balance < fare:
        print("Not enough balance for", trip)
        break
    balance -= fare
    spent += fare
    trip_count += 1
    print(f"{trip}: -{fare}, balance {balance}")

print(f"End of day. Trips: {trip_count}, spent: {spent} so'm")
