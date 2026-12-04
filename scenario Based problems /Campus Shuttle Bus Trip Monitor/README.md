# Campus Shuttle Bus Trip Monitor

## Overview
This Python program analyzes the speed readings of a campus shuttle bus recorded at different checkpoints. It processes speed values entered with the unit suffix 'K', categorizes them based on speed ranges, and determines whether the journey should be flagged for review.

## Speed Categories

| Speed Range | Category |
|-------------|----------|
| Below 30 km/h | Very Slow |
| 30–49 km/h | Normal |
| 50–59 km/h | Fast |
| 60 km/h or above | Overspeed |

## Key Functionalities
- Accepts the number of checkpoints.
- Takes individual speed readings in a format such as `45K`.
- Extracts the numerical speed from each reading.
- Counts the number of readings in each speed category.
- Calculates the average speed.
- Identifies the highest speed recorded.
- Counts readings where the speed is at least 50 km/h.
- Determines whether the journey should be flagged for review.

## Journey Review Conditions

The journey is flagged for review if either of the following conditions is satisfied:

1. At least two readings fall under the Overspeed category.
2. More than 40% of all readings have a speed of at least 50 km/h.

Otherwise, the journey is classified as Not Flagged for Review.

## Concepts Practised
- User input using `input()`
- String manipulation
- String-to-integer conversion
- Removing a unit suffix
- `for` loops
- Conditional statements (`if`, `elif`, `else`)
- Counters and accumulators
- Finding maximum values
- Average and percentage calculations
- Logical operators (`or`)

## Learning Objective
To understand how Python can process formatted input, convert strings into numerical values, categorize data using conditions, and perform basic statistical analysis.

## Files
- `solution.py` – Python implementation of the problem.
