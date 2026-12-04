#Hostel WiFi Usage Monitor
activity = input("Enter WiFi activity record: ").strip().upper()

study = 0
entertainment = 0
gaming = 0
messaging = 0
offline = 0

# Count the time spent on each activity
for char in activity:
    if char == 'S':
        study += 30
    elif char == 'E':
        entertainment += 30
    elif char == 'G':
        gaming += 30
    elif char == 'M':
        messaging += 30
    elif char == 'O':
        offline += 30

# Total number of intervals
total_intervals = len(activity)

# Total online time
online_time = study + entertainment + gaming + messaging

# Percentage of online time spent studying
if online_time > 0:
    academic_percentage = (study / online_time) * 100
else:
    academic_percentage = 0

# Find the highest online activity duration
highest = study

if entertainment > highest:
    highest = entertainment

if gaming > highest:
    highest = gaming

if messaging > highest:
    highest = messaging

# Check whether more than one activity has the highest duration
highest_count = 0

if study == highest:
    highest_count += 1

if entertainment == highest:
    highest_count += 1

if gaming == highest:
    highest_count += 1

if messaging == highest:
    highest_count += 1

# Identify dominant activity
if highest_count > 1:
    dominant = "No clear dominant activity."
elif study == highest:
    dominant = "Study"
elif entertainment == highest:
    dominant = "Entertainment"
elif gaming == highest:
    dominant = "Gaming"
else:
    dominant = "Messaging / social media"

# Healthy digital habits
if academic_percentage >= 50:
    habit_message = "Excellent academic usage"
elif academic_percentage >= 30:
    habit_message = "Balanced usage"
else:
    habit_message = "Needs attention"

# Display results
print("Total intervals:", total_intervals)
print("Total study time:", study, "minutes")
print("Total entertainment time:", entertainment, "minutes")
print("Total gaming time:", gaming, "minutes")
print("Total messaging/social-media time:", messaging, "minutes")
print("Total offline time:", offline, "minutes")
print(f"Percentage of online time spent on academic activity: {academic_percentage}%")
print("Dominant online activity:", dominant)
print(habit_message)
