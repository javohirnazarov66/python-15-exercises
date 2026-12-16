results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2)
]
points = {}

for home, away, home_goals, away_goals in results:
    if home not in points:
        points[home] = 0
    if away not in points:
        points[away] = 0

    if home_goals > away_goals:
        points[home] += 3
    elif home_goals < away_goals:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1

table = sorted(points.items(), key=lambda item: item[1], reverse=True)

for i, (team, score) in enumerate(table, start=1):
    print(f"{i}. {team} - {score} pts")
