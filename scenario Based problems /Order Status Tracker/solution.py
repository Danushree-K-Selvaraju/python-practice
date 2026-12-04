def calculate_cart_total(cart_items, delivery_charge=50.0):
    total = 0.0
    for item in cart_items:
        total += item["price"] * item["quantity"]
    if total >= 500.0:             # assumed: at least 500 gets free delivery
        return total
    return total + delivery_charge

def update_order_status(order_registry, new_status):
    order_registry["current_status"] = new_status
    if new_status == "Delivered":
        order_registry["estimated_days"] = 0
    return order_registry

cart = [{"item_name": "Pen", "price": 20.0, "quantity": 5}, {"item_name": "Book", "price": 150.0, "quantity": 2}]
print(calculate_cart_total(cart))                       # 400 + 50 delivery = 450.0
print(calculate_cart_total(cart + [{"item_name": "Bag", "price": 300.0, "quantity": 1}]))   # 700.0, free delivery
print(update_order_status({"order_id": "OD1", "current_status": "Shipped", "estimated_days": 2}, "Delivered"))
