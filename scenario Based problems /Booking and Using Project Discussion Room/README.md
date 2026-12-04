# Booking and Using Project Discussion Room

## Overview
This Python program manages and analyzes discussion room bookings made by student teams in a college. Each booking contains the team name, start time, end time, and number of students. The program analyzes room usage, calculates booking durations, identifies frequently booking teams, and allows booking modifications.

## Booking Information

Each booking consists of:

- Team name
- Start time (24-hour format)
- End time (24-hour format)
- Number of students in the group

## Key Functionalities

### Booking Analysis
- Calculates the total number of bookings.
- Calculates total room usage in hours.
- Identifies the longest booking.
- Identifies the booking with the largest group.
- Calculates total student-hours of room usage.

### Group Analysis
- Identifies bookings involving at least five students.
- Counts the number of bookings made by each team.
- Identifies the team that used the room most frequently.

### Room Usage Analysis
- Checks whether the room was used continuously throughout the day.
- Identifies gaps between consecutive bookings.

### Booking Modifications
- Removes cancelled bookings.
- Extends a team's booking duration by one hour when requested.

### Final Report
The program generates a summary containing:
- Total bookings
- Total room usage
- Longest booking
- Largest group
- Total student-hours
- Teams using the room more than once

## Concepts Practised
- Lists and nested lists
- Dictionaries for storing team booking counts
- List traversal using `for` loops
- Conditional statements
- Searching and filtering records
- Time and duration calculations
- Accumulators and counters
- Finding maximum values
- Adding and removing list elements
- Updating existing records
- Data organization and manipulation

## Learning Objective
To understand how Python can manage structured booking records, perform calculations on stored data, identify patterns, and modify records using lists and dictionaries.

## Files
- `solution.py` – Python implementation of the problem.
