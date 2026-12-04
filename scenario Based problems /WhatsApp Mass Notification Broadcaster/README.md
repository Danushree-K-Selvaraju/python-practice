## Scenario
Class Representatives announce things on WhatsApp, either to specific roll numbers or to everyone, with different priorities and audit details.

## Problem Statement
Write `send_broadcast_notice(sender_title, message, *recipient_rolls, priority="NORMAL", **audit_info)` and demonstrate three notifications.

## Concepts Used
- `*args` and `**kwargs` together
- Default parameter
- `len()` of a tuple
- Returning a structured dictionary
- Conditional expression

## Input
- `sender_title`, `message`: required strings
- `*recipient_rolls`: any number of roll numbers
- `priority`: `NORMAL` (default), `HIGH` or `URGENT`
- `**audit_info`: e.g. `course_code`, `room_no`, `timestamp`

## Output
A dictionary with: `from`, `text`, `priority`, `target_count`, `recipients`, `meta`.

## Sample
```
send_broadcast_notice("CR", "Lab moved to Friday")
  -> priority NORMAL, target_count 'ALL', recipients 'Everyone'

send_broadcast_notice("CR", "Bring records", "CB.EN.U4CSE26101", "CB.EN.U4CSE26102", priority="HIGH")
  -> priority HIGH, target_count 2

send_broadcast_notice("CR", "Test at 10:30", "CB.EN.U4CSE26105", priority="URGENT",
                      course_code="23CSE101", room_no="L201", timestamp="10:30 AM")
  -> {'from': 'CR', 'text': 'Test at 10:30', 'priority': 'URGENT', 'target_count': 1,
      'recipients': ['CB.EN.U4CSE26105'], 'meta': {'course_code': '23CSE101', 'room_no': 'L201', 'timestamp': '10:30 AM'}}
```

## Key Points / Clues
- No roll numbers means the notice goes to **everyone**.
- `target_count` is the length of the `recipient_rolls` tuple.
- Priority and metadata must be passed by name; positional arguments after the message are all treated as roll numbers.
- The three demo calls required are: basic (everyone), high priority to specific rolls, urgent with metadata.
