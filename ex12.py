def fare(km, minutes, is_night):
    price = 5000 + 2000 * km + 300 * minutes
    if is_night:
        price *= 1.5
    return round(price / 100) * 100

rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

for i in range(len(rides)):
    km, minutes, is_night = rides[i]
    time = "night" if is_night else "day"
    price = fare(km, minutes, is_night)
    print(f"Ride {i + 1}: {km} km, {minutes} min, {time} -> {price} so'm")
