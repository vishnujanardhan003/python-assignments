"""
task:
--------
#print customer names who is using UPI payment method 
#print customer names who is purchasing quantity more than 1
#print customer names who is purchasing other than electornics category
"""

customers = [
    {"name": "Ravi", "payment": "UPI", "quantity": 2, "category": "electronics"},
    {"name": "Sita", "payment": "Cash", "quantity": 1, "category": "clothing"},
    {"name": "Ram", "payment": "UPI", "quantity": 3, "category": "groceries"}
]

i = 0

while i < len(customers):
    customer = customers[i]

    # 1. UPI users
    if customer["payment"] == "UPI":
        print("UPI Customer:", customer["name"])

    # 2. Quantity > 1
    if customer["quantity"] > 1:
        print("More than 1 item:", customer["name"])

    # 3. Not electronics
    if customer["category"] != "electronics":
        print("Non-electronics:", customer["name"])

    i += 1