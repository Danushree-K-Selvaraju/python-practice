## Scenario
A smartwatch app checks at the end of the day whether you met your step goal and how many calories you burned.

## Problem Statement
Write two functions: `check_step_goal(user_profile, total_steps_walked)` and `calculate_calories_burned(activity_log)`.

## Concepts Used
- Dictionaries
- Functions with `return`
- `if/else`
- Looping over a dictionary
- `round()`

## Input
- `user_profile` (dict): `name`, `daily_step_goal`, `weight_kg`
- `activity_log` (dict): activity name -> minutes (`walking`, `running`, `cycling`, `studying`)
- `total_steps_walked` (int)

## Output
- `check_step_goal`: `Goal Met!` if steps >= goal, otherwise `Keep Walking!`
- `calculate_calories_burned`: total kcal rounded to 1 decimal place

## Sample
```
profile = {"name": "Ananya", "daily_step_goal": 8000, "weight_kg": 60.0}
log = {"walking": 45, "running": 20, "studying": 180, "cycling": 15}

check_step_goal(profile, 8500)  -> Goal Met! (8500/8000 steps)
check_step_goal(profile, 6200)  -> Keep Walking! (1800 steps remaining)
calculate_calories_burned(log)  -> 770.0
```

## Key Points / Clues
- Burn rates (kcal/min): walking 4.0, running 10.0, cycling 8.0, sitting/studying 1.5.
- Hand check: 45x4 + 20x10 + 180x1.5 + 15x8 = 180 + 200 + 270 + 120 = **770**.
- Looping over a dictionary gives its **keys**; use the key to read the minutes.
- Steps exactly equal to the goal counts as **Goal Met** (`>=`).
- Functions should **return** the value; print outside the function.
