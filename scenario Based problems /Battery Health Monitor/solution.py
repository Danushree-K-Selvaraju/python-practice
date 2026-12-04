battery = input("Enter battery readings separated by spaces: ").strip()

parts = battery.split()

readings = []

for value in parts:
    readings.append(int(value))

first_reading = readings[0]
final_reading = readings[len(readings) - 1]

total_drop = first_reading - final_reading

normal = 0
fast_discharge = 0
sudden_discharge = 0

largest_drop = 0

for i in range(1, len(readings)):
    drop = readings[i - 1] - readings[i]

    if drop >= 1 and drop <= 10:
        normal += 1
        print(readings[i - 1], "->", readings[i], ": Normal")

    elif drop >= 11 and drop <= 20:
        fast_discharge += 1
        print(readings[i - 1], "->", readings[i], ": Fast Discharge")

    elif drop > 20:
        sudden_discharge += 1
        print(readings[i - 1], "->", readings[i], ": Sudden Discharge")

    if drop > largest_drop:
        largest_drop = drop


# Overall battery behaviour

if sudden_discharge > 0:
    overall = "Suspicious"

elif fast_discharge > 0:
    overall = "Needs Observation"

else:
    overall = "Healthy"


print()
print("First battery reading:", first_reading)
print("Final battery reading:", final_reading)
print("Total battery drop:", total_drop)
print("Largest consecutive drop:", largest_drop)
print("Normal intervals:", normal)
print("Fast Discharge intervals:", fast_discharge)
print("Sudden Discharge intervals:", sudden_discharge)
print("Overall battery behavior:", overall)
