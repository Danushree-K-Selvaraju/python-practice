bookings = [("Alpha", 9, 11, 4), ("Beta", 11, 12, 5), ("Alpha", 13, 15, 3), ("Gamma", 15, 18, 6)]

total_hours = 0
student_hours = 0
longest = bookings[0]
largest = bookings[0]
big_groups = []
team_count = {}

for b in bookings:
    hours = b[2] - b[1]
    total_hours += hours
    student_hours += hours * b[3]
    if hours > longest[2] - longest[1]:
        longest = b
    if b[3] > largest[3]:
        largest = b
    if b[3] >= 5:
        big_groups.append(b[0])
    team_count[b[0]] = team_count.get(b[0], 0) + 1

top_team = ""
top_n = 0
for team in team_count:
    if team_count[team] > top_n:
        top_n = team_count[team]
        top_team = team

bookings.sort(key=lambda b: b[1])      # sort by start time
continuous = True
for i in range(len(bookings) - 1):
    if bookings[i][2] != bookings[i + 1][1]:
        continuous = False

print("Total bookings:", len(bookings))
print("Total room usage:", total_hours, "hours")
print("Longest booking:", longest[0], f"({longest[2]-longest[1]} hours)")
print("Largest group:", largest[0], f"({largest[3]} students)")
print("Total student-hours:", student_hours)
print("Bookings with >= 5 students:", big_groups)
print("Teams using room more than once:", [t for t in team_count if team_count[t] > 1])
print("Most frequent team:", top_team, f"({top_n} times)")
print("Used continuously:", "Yes" if continuous else "No (gaps exist)")

cancel = "Beta"                         # cancelled booking: rebuild the list without it
remaining = []
for b in bookings:
    if b[0] != cancel:
        remaining.append(b)
bookings = remaining

extend = "Alpha"                        # tuple is immutable: REPLACE it
for i in range(len(bookings)):
    if bookings[i][0] == extend:
        t, s, e, n = bookings[i]
        bookings[i] = (t, s, e + 1, n)
        break                           # first booking of that team only
print("After changes:", bookings)
