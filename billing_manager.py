def calculate_item_totals(orders: dict, order_id: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return
    
    order = orders[order_id]
    print(f"\n--- Item Totals for Order {order_id} ---")
    
    if not order["items"]:
        print("No items in this order.")
        return
    
    for item in order["items"]:
        item_total = item["price"] * item["quantity"]
        print(f"{item['name']} x{item['quantity']} → ₹{item_total}")

def calculate_subtotal(orders: dict, order_id: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return 0
    
    order = orders[order_id]
    print(f"\n--- Subtotal for Order {order_id} ---")
    
    if not order["items"]:
        print("No items in this order.")
        return 0
    
    subtotal = 0
    for item in order["items"]:
        item_total = item["price"] * item["quantity"]
        subtotal += item_total
        print(f"{item['name']} x{item['quantity']} → ₹{item_total}")
    
    print(f"Subtotal: ₹{subtotal}")
    return subtotal

def generate_bill_summary(orders: dict, order_id: int):
    order = orders[order_id]
    print(f"\n--- Final Bill Summary for Order {order_id} ---")
    print(f"Table Number : {order['table_number']}")
    print(f"Customer Name: {order['customer_name']}")
    print(f"Status       : {order['status']}")
    print("\n")
    subtotal = calculate_subtotal(orders, order_id)
    print(f"\nSubtotal: ₹{subtotal}")
    print("Thank you for dining with us!")