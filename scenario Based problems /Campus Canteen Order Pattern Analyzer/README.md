# Campus Canteen Order Pattern Analyzer

## Overview
This Python program analyzes food ordering patterns in a college canteen. It takes individual food item codes as input, counts the number of orders for each item, identifies the most frequently ordered item, and determines whether the observation period represents a heavy fast-food period.

## Food Item Codes

| Code | Food Item |
|------|-----------|
| B | Burger |
| S | Sandwich |
| F | French Fries |
| P | Pizza |
| C | Cold Coffee |
| J | Juice |

## Key Functionalities
- Accepts the total number of orders from the user.
- Takes the food item code for each order.
- Counts the orders for all six food categories.
- Identifies the most frequently ordered item.
- Calculates the percentage of Burger and Pizza orders among all orders.
- Classifies the observation period as either:
  - Heavy Fast-Food Period
  - Normal Period

## Heavy Fast-Food Period Conditions

The observation period is classified as a Heavy Fast-Food Period when both conditions are satisfied:

1. Burger and Pizza orders together account for at least 40% of all orders.
2. The combined number of Burger and Pizza orders is at least 5.

If either condition is not satisfied, the period is classified as a Normal Period.

## Concepts Practised
- User input using `input()`
- Variables and counters
- `for` loops
- Conditional statements (`if`, `elif`, `else`)
- Counting occurrences
- Finding the maximum frequency
- Percentage calculations
- Logical operators (`and`)

## Learning Objective
To understand how Python can be used to analyze repeated data, count occurrences, identify patterns, and make decisions based on numerical conditions.

## Files
- `solution.py` – Python implementation of the problem.
