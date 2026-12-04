def check_step_goal(user_profile, total_steps_walked):
    goal = user_profile["daily_step_goal"]
    if total_steps_walked >= goal:
        return f"Goal Met! ({total_steps_walked}/{goal} steps)"
    return f"Keep Walking! ({goal - total_steps_walked} steps remaining)"

def calculate_calories_burned(activity_log):
    rates = {"walking": 4.0, "running": 10.0, "cycling": 8.0, "studying": 1.5, "sitting": 1.5}
    total = 0.0
    for activity in activity_log:
        total += activity_log[activity] * rates.get(activity, 0)
    return round(total, 1)

profile = {"name": "Ananya", "daily_step_goal": 8000, "weight_kg": 60.0}
log = {"walking": 45, "running": 20, "studying": 180, "cycling": 15}
print(check_step_goal(profile, 8500), "|", check_step_goal(profile, 6200), "|", calculate_calories_burned(log), "kcal")
