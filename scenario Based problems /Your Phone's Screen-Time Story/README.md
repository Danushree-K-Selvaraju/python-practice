# Your Phone's Screen-Time Story

## Overview
This Python program analyzes smartphone screen-time records collected over one week. Each record contains the day, application name, and number of minutes spent using that application. The program calculates weekly and daily screen-time statistics, analyzes entertainment usage, and identifies high-screen-time days.

## Data Structure

The screen-time records are stored as a list of tuples.

Each tuple contains:
- Day
- Application name
- Minutes used

Example:

```python
("Monday", "Instagram", 45)
```

This represents 45 minutes of Instagram usage on Monday.

## Key Functionalities

### Overall Screen-Time Analysis
- Counts the total number of app-usage records.
- Calculates total screen time for the week.
- Calculates total entertainment screen time.
- Determines the percentage of screen time spent on entertainment.

### Daily Analysis
- Calculates average daily screen time.
- Calculates average daily entertainment screen time.
- Identifies the day with the highest and lowest total screen time.
- Identifies the day with the highest and lowest entertainment screen time.

### App-Wise Analysis
- Calculates the total minutes spent on each application.
- Identifies the application with the highest usage.
- Counts the number of different applications used.

### High-Screen-Time Analysis
- Identifies days when total screen time exceeds 180 minutes.

## Entertainment Classification

Entertainment applications are selected and defined within the program. Examples include Instagram, YouTube, Netflix, Spotify, and gaming applications.

## Concepts Practised
- Lists and tuples
- Dictionaries
- Nested data processing
- List traversal using `for` loops
- Grouping records by day and application
- Counting and accumulating values
- Percentage calculations
- Average calculations
- Finding maximum and minimum values
- Conditional statements
- Data analysis and classification

## Learning Objective
To understand how Python can process structured records, group information by categories, calculate statistics, identify usage patterns, and make decisions based on collected data.

## Files
- `solution.py` – Python implementation of the problem.
