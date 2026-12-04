def send_broadcast_notice(sender_title, message, *recipient_rolls, priority="NORMAL", **audit_info):
    return {"from": sender_title, "text": message, "priority": priority,
            "target_count": len(recipient_rolls) if recipient_rolls else "ALL",
            "recipients": list(recipient_rolls) if recipient_rolls else "Everyone", "meta": audit_info}

print(send_broadcast_notice("CR", "Lab moved to Friday"))
print(send_broadcast_notice("CR", "Bring records", "CB.EN.U4CSE26101", "CB.EN.U4CSE26102", priority="HIGH"))
print(send_broadcast_notice("CR", "Test at 10:30", "CB.EN.U4CSE26105", priority="URGENT",
                            course_code="23CSE101", room_no="L201", timestamp="10:30 AM"))
