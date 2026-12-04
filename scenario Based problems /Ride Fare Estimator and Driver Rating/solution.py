def calculate_fare(distance_km, vehicle_type, is_surge=False):
    rate = {"Bike": 8, "Auto": 12, "Cab": 18}
    minimum = {"Bike": 30, "Auto": 50, "Cab": 50}
    fare = distance_km * rate[vehicle_type]
    if fare < minimum[vehicle_type]:
        fare = minimum[vehicle_type]
    if is_surge:
        fare = fare * 1.5
    return round(fare)

def add_trip_rating(driver_profile, new_rating):
    driver_profile["total_rating_sum"] += new_rating
    driver_profile["total_trips"] += 1
    return round(driver_profile["total_rating_sum"] / driver_profile["total_trips"], 2)

print(calculate_fare(2, "Bike"), calculate_fare(10, "Auto"), calculate_fare(10, "Cab", True))
d = {"driver_name": "Kumar", "vehicle_type": "Cab", "total_rating_sum": 44.0, "total_trips": 10}
print(add_trip_rating(d, 5.0))
