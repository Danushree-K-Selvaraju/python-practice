## Scenario
Ride apps compute a fare from distance, vehicle type and surge, and update the driver's average rating after each trip.

## Problem Statement
Write `calculate_fare(distance_km, vehicle_type, is_surge=False)` and `add_trip_rating(driver_profile, new_rating)`.

## Concepts Used
- Dictionaries as lookup tables
- Default parameter
- Order of operations in a calculation
- `round()`
- Updating dictionary values

## Input
- `distance_km` (number), `vehicle_type` (`Bike` / `Auto` / `Cab`), `is_surge` (bool)
- `driver_profile` (dict): `driver_name`, `vehicle_type`, `total_rating_sum`, `total_trips`
- `new_rating` (number)

## Output
- `calculate_fare`: fare rounded to the nearest integer
- `add_trip_rating`: new average rating rounded to 2 decimals

## Sample
```
Base rate/km: Bike 8, Auto 12, Cab 18      Minimum fare: Bike 30, Auto 50, Cab 50

calculate_fare(2, "Bike")        -> 30    (16 is below the minimum)
calculate_fare(10, "Auto")       -> 120
calculate_fare(10, "Cab", True)  -> 270   (180 x 1.5)

driver = {..., "total_rating_sum": 44.0, "total_trips": 10}
add_trip_rating(driver, 5.0)     -> 4.45  (49 / 11)
```

## Key Points / Clues
- Order matters: distance x rate -> apply **minimum fare** -> apply **surge** -> round.
- Keep the rates and minimum fares in dictionaries keyed by vehicle type instead of a long `if/elif`.
- `round()` in Python rounds exact halves to the nearest even number (`round(2.5)` is 2).
- The average uses the **new** sum and the **new** trip count.
