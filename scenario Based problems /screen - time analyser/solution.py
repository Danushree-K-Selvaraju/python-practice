record = input("Enter today's activity record: ").strip().upper()

total = len(record)
a = s = e = g = o = 0
run = best = 0
for ch in record:
    if ch == 'A': a += 1
    elif ch == 'S': s += 1
    elif ch == 'E': e += 1
    elif ch == 'G': g += 1
    else: o += 1
    if ch != 'A':
        run += 1
        if run > best:
            best = run
    else:
        run = 0

pct = a / total * 100 if total > 0 else 0
print("Total events:", total, "| Academic:", a, "| Social:", s, "| Entertainment:", e, "| Gaming:", g, "| Other:", o)
print(f"Academic percentage: {pct:.2f}")
print("Longest non-academic stretch:", best)
if pct >= 60:
    print("Excellent academic focus")
elif best <= 4:
    print("Needs improvement")
else:
    print("High distraction period")
