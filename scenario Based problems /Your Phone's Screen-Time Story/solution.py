usage = [
    ("Monday", "Instagram", 45), ("Monday", "YouTube", 80), ("Monday", "WhatsApp", 35),
    ("Tuesday", "Instagram", 60), ("Tuesday", "YouTube", 40), ("Tuesday", "WhatsApp", 25),
    ("Wednesday", "Instagram", 90), ("Wednesday", "Netflix", 100), ("Wednesday", "WhatsApp", 30),
    ("Thursday", "YouTube", 20), ("Thursday", "WhatsApp", 15),
]
entertainment = ["Instagram", "YouTube", "Netflix", "Spotify"]

day_total, day_ent, app_total = {}, {}, {}
total = ent = 0
for day, app, mins in usage:
    total += mins
    day_total[day] = day_total.get(day, 0) + mins
    app_total[app] = app_total.get(app, 0) + mins
    if app in entertainment:
        ent += mins
        day_ent[day] = day_ent.get(day, 0) + mins
    elif day not in day_ent:
        day_ent[day] = 0

days = len(day_total)
print("Records:", len(usage), "| Total:", total, "min")
print(f"Entertainment: {ent} min ({ent/total*100:.1f}%)")
print(f"Avg daily: {total/days:.1f} min | Avg daily entertainment: {ent/days:.1f} min")
print("Highest day:", max(day_total, key=day_total.get), "| Lowest day:", min(day_total, key=day_total.get))
print("Highest ent day:", max(day_ent, key=day_ent.get), "| Lowest ent day:", min(day_ent, key=day_ent.get))
print("Per app:", app_total)
print("Top app:", max(app_total, key=app_total.get), "| Different apps:", len(app_total))
print("High-screen-time days:", [d for d in day_total if day_total[d] > 180])
