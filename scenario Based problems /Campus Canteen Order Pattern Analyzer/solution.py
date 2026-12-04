n = int(input("Enter number of items: "))
counts = {"B": 0, "S": 0, "F": 0, "P": 0, "C": 0, "J": 0}
names = {"B": "Burger", "S": "Sandwich", "F": "French Fries", "P": "Pizza", "C": "Cold Coffee", "J": "Juice"}

for i in range(1, n + 1):
    code = input(f"Enter item {i}: ").strip().upper()
    if code in counts:
        counts[code] += 1
    else:
        print("Invalid code ignored")

for code in counts:
    print(f"{names[code]}: {counts[code]}")

top_code = "B"
for code in counts:
    if counts[code] > counts[top_code]:
        top_code = code
print("Most ordered:", names[top_code])

valid = sum(counts.values())
bp = counts["B"] + counts["P"]
pct = bp / valid * 100 if valid > 0 else 0
print(f"Burger + Pizza: {pct:.1f}%")
if pct >= 40 and bp >= 5:
    print("Heavy fast-food period")
else:
    print("Normal period")
