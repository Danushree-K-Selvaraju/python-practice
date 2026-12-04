n = int(input("Enter number of checkpoints: "))
slow = normal = fast = over = 0
total_speed = 0
highest = 0
for i in range(1, n + 1):
    reading = input(f"Enter reading {i}: ").strip().upper()
    speed = int(reading[:-1])          # drop the trailing 'K'
    total_speed += speed
    if speed > highest:
        highest = speed
    if speed < 30:
        slow += 1
    elif speed < 50:
        normal += 1
    elif speed < 60:
        fast += 1
    else:
        over += 1

fifty_plus = fast + over
print("Very Slow:", slow, "| Normal:", normal, "| Fast:", fast, "| Overspeed:", over)
print(f"Average speed: {total_speed / n:.2f} km/h")
print("Highest speed:", highest, "km/h")
print("Readings >= 50 km/h:", fifty_plus)
if over >= 2 or fifty_plus / n > 0.40:
    print("Flag for review: Yes")
else:
    print("Flag for review: No")
