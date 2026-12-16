temps = [-2, 1, 4, 3, -1, 0, 5]
warmest = temps[0]
coldest = temps[0]
warmest_day = 1
coldest_day = 1
below_zero = 0
above_zero = []

for i in range(len(temps)):
    if temps[i] > warmest:
        warmest = temps[i]
        warmest_day = i + 1
    if temps[i] < coldest:
        coldest = temps[i]
        coldest_day = i + 1
    if temps[i] < 0:
        below_zero += 1
    if temps[i] > 0:
        above_zero.append(temps[i])

print(f"Warmest: day {warmest_day} ({warmest}°C), Coldest: day {coldest_day} ({coldest}°C)")
print(f"Days below zero: {below_zero}")
print("Above zero:", above_zero)
