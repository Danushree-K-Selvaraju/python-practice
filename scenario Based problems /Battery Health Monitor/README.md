# Battery Health Monitor

## Problem Overview

Developed a Python program to analyze laptop battery readings and identify unusual battery discharge patterns.

The program accepts multiple battery percentage readings as a single string, with individual readings separated by spaces.

Example input:
`98 91 84 60 59 55 52 48`

The program examines consecutive battery readings to classify discharge behaviour.

## Battery Discharge Classification

| Battery Drop | Behaviour |
|---|---|
| 1–10 percentage points | Normal |
| 11–20 percentage points | Fast Discharge |
| More than 20 percentage points | Sudden Discharge |

## Key Functionalities

- Identifies the first and final battery readings.
- Calculates the total battery drop.
- Finds the largest drop between consecutive readings.
- Classifies individual discharge intervals.
- Determines the overall battery health behaviour.

## Overall Battery Health Classification

| Condition | Classification |
|---|---|
| No sudden discharge and largest drop is at most 10 | Healthy |
| Fast discharge occurs without sudden discharge | Needs Observation |
| At least one sudden discharge occurs | Suspicious |

## Concepts Practiced

- String input handling.
- Converting string values into integers.
- List creation and traversal.
- `for` loops and conditional statements.
- Comparing consecutive list elements.
- Tracking maximum values.
- Counters and accumulator variables.
- Basic data analysis and logical reasoning.

## Learning Objective

Understand how Python can process numerical readings, identify changes between consecutive values, and classify patterns using loops, conditions, lists, and arithmetic operations.

This problem introduces practical applications of Python in monitoring and analyzing real-world data.

## Files

- `solution.py` – Python implementation of the Battery Health Monitor.
