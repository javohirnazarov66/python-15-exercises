attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1]
}
perfect_attendance = []

for name, lessons in attendance.items():
    percentage = sum(lessons) / len(lessons) * 100
    if percentage < 80:
        print(f"{name}: {percentage:.0f}% WARNING")
    else:
        print(f"{name}: {percentage:.0f}%")
    if percentage == 100:
        perfect_attendance.append(name)

print("Perfect attendance:", ", ".join(perfect_attendance))
