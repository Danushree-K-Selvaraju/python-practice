# Hostel WiFi Usage Monitor

## Problem Overview

Developed a Python program to monitor and analyze a student's hostel WiFi activity during evening hours.

The program accepts an activity record represented by a string of character codes. Each character represents the activity performed during a 30-minute interval.

### Activity Codes

| Code | Activity |
|---|---|
| S | Studying / Academic Work |
| E | Entertainment |
| G | Gaming |
| M | Messaging / Social Media |
| O | Offline |

For example, `SSSMEEMGOO` represents 10 half-hour intervals (5 hours).

## Key Functionalities

- Calculates the total number of recorded intervals.
- Calculates the total time spent on each activity in minutes.
- Determines the percentage of online time spent on academic activities.
- Identifies the student's dominant online activity.
- Handles situations where multiple activities share the highest duration by reporting "No clear dominant activity."
- Classifies academic usage based on the percentage of study time:
  - **Excellent academic usage:** Study accounts for at least 50% of online time.
  - **Balanced usage:** Study accounts for 30–49% of online time.
  - **Needs attention:** Study accounts for less than 30% of online time.

## Concepts Practiced

- String traversal using `for` loops.
- Conditional statements (`if`, `elif`, `else`).
- Counters and accumulator variables.
- Arithmetic operations and percentage calculations.
- Finding maximum values.
- Handling multiple conditions and ties.
- Basic problem-solving and logical thinking.

## Learning Objective

Understand how Python can be used to analyze real-world activity records through string processing, loops, conditional statements, and mathematical calculations.

This problem strengthens logical thinking and introduces practical approaches to data analysis using basic Python concepts.

## Files

- `solution.py` – Python implementation of the Hostel WiFi Usage Monitor.
