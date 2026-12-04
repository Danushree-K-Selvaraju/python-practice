def can_start_stream(account_info, active_streams):
    return len(active_streams) < account_info["max_screens"]

def stop_stream(active_streams, device_id):
    if device_id in active_streams:
        active_streams.pop(device_id)
        return f"Stream stopped on {device_id}"
    return "Device not active."

plan = {"plan_name": "Standard", "max_screens": 2}
streams = {"TV1": {"user_profile": "Asha", "movie_title": "Leo"}, "PH2": {"user_profile": "Ravi", "movie_title": "Jailer"}}
print(can_start_stream(plan, streams))   # False (2 of 2 screens used)
print(stop_stream(streams, "PH2"))        # Stream stopped on PH2
print(can_start_stream(plan, streams))   # True
print(stop_stream(streams, "XX"))         # Device not active.
