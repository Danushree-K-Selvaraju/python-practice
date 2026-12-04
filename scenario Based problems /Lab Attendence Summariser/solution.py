Attendence = input("Enter the attendence:").strip().upper()
# it takes input as PPPPPLLLAAAPL 
# creating accumulaters
Presence = 0
Absence = 0
Late_arrival = 0
number_of_sessions = 0

# total  number of sessions
for char in Attendence:
    number_of_sessions += 1

for char in Attendence:
    if (char == 'P'):
        Presence += 1
    elif(char == 'A'):
        Absence += 1
    else:
        Late_arrival +=1

# Attendence percentage
attendence_percentage = ((Presence + Late_arrival) / number_of_sessions) *  100

# max consecutive absentees:
max_absentees = 0
current_absentees = 0

for char in Attendence:
    if char == "A":
        current_absentees += 1
        if current_absentees > max_absentees:
            max_absentees = current_absentees
    else:
        current_absentees = 0

# displaying the results
print("Total number of sessions:", number_of_sessions)
print("The number of sessions in which the student was present:", Presence)
print(" The number of absences:", Absence)
print("The number of late arrivals:", Late_arrival )
print("The attendance percentage:", attendence_percentage)
print("The Maximum consecutive absences:", max_absentees)

if (attendence_percentage >= 75):
    print("Eligible: yes")
else:
    print("Eligible: No")
