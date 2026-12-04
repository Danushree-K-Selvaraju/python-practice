## Scenario
Streaming services limit how many screens can play at once on one account (for example 2 on Standard, 4 on Premium).

## Problem Statement
Write `can_start_stream(account_info, active_streams)` and `stop_stream(active_streams, device_id)`.

## Concepts Used
- Dictionary of dictionaries
- `len()` on a dictionary
- `in` membership test
- `.pop()` / `del`
- Functions returning `bool` and `str`

## Input
- `account_info` (dict): `plan_name`, `max_screens`
- `active_streams` (dict): `device_id -> {"user_profile": ..., "movie_title": ...}`
- `device_id` (str)

## Output
- `can_start_stream`: `True` if active streams < max screens, else `False`
- `stop_stream`: `Stream stopped on <device_id>` or `Device not active.`

## Sample
```
plan = {"plan_name": "Standard", "max_screens": 2}
streams = {"TV1": {...}, "PH2": {...}}

can_start_stream(plan, streams)  -> False   (2 of 2 screens used)
stop_stream(streams, "PH2")      -> Stream stopped on PH2
can_start_stream(plan, streams)  -> True    (1 of 2 screens used)
stop_stream(streams, "XX")      -> Device not active.
```

## Key Points / Clues
- Use strict `<`: when 2 of 2 screens are in use, a third stream must be blocked.
- Check `device_id in active_streams` **before** popping so a missing device does not raise an error.
- Removing from the dictionary inside the function changes the caller's dictionary too (dictionaries are mutable).
