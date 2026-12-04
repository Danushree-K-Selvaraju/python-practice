# Student's Daily Screen-Time Analyzer

## Overview
This Python program analyzes a student's smartphone usage pattern during an academic day. It takes an activity string as input, where each character represents one phone-use event, and calculates the time-use pattern based on different activity categories.

## Activity Codes

| Code | Activity |
|------|----------|
| A | Academic Work |
| S | Social Media |
| E | Entertainment |
| G | Gaming |
| O | Other |

## Key Functionalities
- Accepts the complete activity record as a string.
- Calculates the total number of activity events.
- Counts the occurrences of each activity category.
- Calculates the percentage of academic activity.
- Identifies the longest continuous stretch of non-academic activity.
- Classifies the student's day into one of three categories:
  - Excellent Academic Focus
  - Needs Improvement
  - High Distraction Period

## Day Classification Rules

- **Excellent Academic Focus:** Academic activity is at least 60%.
- **Needs Improvement:** Academic activity is below 60%, and the longest continuous non-academic stretch is at most 4 events.
- **High Distraction Period:** Academic activity is below 60%, and the longest continuous non-academic stretch is at least 5 events.

## Concepts Practised
- String input and traversal
- String length using `len()`
- `for` loops
- Conditional statements (`if`, `elif`, `else`)
- Counting occurrences using counters
- Percentage calculations
- Tracking consecutive characters
- Finding the maximum value

## Learning Objective
To understand how Python can analyze character-based data, count activity patterns, track consecutive events, and classify results using conditional logic.

## Files
- `solution.py` – Python implementation of the problem.
