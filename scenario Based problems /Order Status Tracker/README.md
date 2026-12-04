## Scenario
Orders move through Ordered -> Shipped -> Out for Delivery -> Delivered, and customers check the status and the total they paid.

## Problem Statement
Write `calculate_cart_total(cart_items, delivery_charge=50.0)` and `update_order_status(order_registry, new_status)`.

## Concepts Used
- List of dictionaries
- Default parameter value
- Accumulator loop
- Mutating a dictionary
- `if` condition

## Input
- `cart_items` (list of dicts): `item_name`, `price`, `quantity`
- `order_registry` (dict): `order_id`, `current_status`, `estimated_days`
- `new_status` (str)

## Output
- `calculate_cart_total`: final amount (items total + delivery if applicable)
- `update_order_status`: the updated registry dictionary

## Sample
```
cart = [{"item_name": "Pen", "price": 20.0, "quantity": 5},
        {"item_name": "Book", "price": 150.0, "quantity": 2}]
calculate_cart_total(cart)                -> 450.0   (400 + 50 delivery)
calculate_cart_total(cart + Bag 300 x 1)  -> 700.0   (free delivery)

update_order_status({"order_id": "OD1", "current_status": "Shipped", "estimated_days": 2}, "Delivered")
  -> {'order_id': 'OD1', 'current_status': 'Delivered', 'estimated_days': 0}
```

## Key Points / Clues
- Item total = sum of `price x quantity` over every item.
- The question text says "If the total item price is 500.0"; this is read as **at least 500.0** (`>=`), which gives free delivery.
- Delivery is added **only** when the item total is below the free-delivery limit.
- Setting status to `Delivered` must also set `estimated_days` to 0.
