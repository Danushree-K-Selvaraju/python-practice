menu = [
    ("Monday",    ["Idli", "Sambar", "Rice", "Dal", "Curd"]),
    ("Tuesday",   ["Dosa", "Chutney", "Rice", "Rajma", "Banana"]),
    ("Wednesday", ["Poori", "Chole", "Rice", "Dal", "Curd"]),
    ("Thursday",  ["Upma", "Sambar", "Rice", "Dal"]),
    ("Friday",    ["Dosa", "Chutney", "Rice", "Sambar"]),
]

freq = {}
for day in menu:
    for dish in day[1]:
        freq[dish] = freq.get(dish, 0) + 1

print("Different dishes:", len(freq))
dish = "Dal"
print(dish, "served on:", [d[0] for d in menu if dish in d[1]])
print("Dishes on multiple days:", [x for x in freq if freq[x] > 1])
rice_days = 0
for d in menu:
    if "Rice" in d[1]:
        rice_days += 1
print("Days with Rice:", rice_days)
biggest = menu[0]
for d in menu:
    if len(d[1]) > len(biggest[1]):
        biggest = d
print("Largest menu:", biggest[0], f"({len(biggest[1])} dishes)")
print("Times", dish, "served:", freq[dish])

for d in menu:                  # add Fruit to every day
    d[1].append("Fruit")
for d in menu:
    if d[0] == "Friday":
        d[1].append("Curd")     # Curd was omitted on Friday
    if d[0] == "Wednesday":
        d[1][d[1].index("Poori")] = "Chapathi"   # replace Poori

print("Summary:")
for d in menu:
    print(f"  {d[0]}: {len(d[1])} dishes")
