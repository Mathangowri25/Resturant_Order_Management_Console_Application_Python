def create_new_order(orders: dict, order_id: int, table_number: int = None, customer_name: str = None):
    if order_id in orders:
        print(f"Order ID {order_id} already exists.")
    else:
        orders[order_id] = {
            "table_number": table_number,
            "customer_name": customer_name,
            "items": [],         
            "status": "Pending"  
        }
        print(f"New order {order_id} created successfully.")

def add_item_order(menu: dict, orders: dict, order_id: int, id: int, quantity: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return orders
    
    if id not in menu:
        print(f"Item ID {id} not found in menu.")
        return orders
    
    if not menu[id].get("availability", False):
        print(f"Sorry, {menu[id]['name']} is not available.")
        return orders
    
    orders[order_id]["items"].append({
        "item_id": id,
        "name": menu[id]["name"],
        "quantity": quantity,
        "price": menu[id]["price"]
    })
    print(f"Added {quantity} x {menu[id]['name']} to order {order_id}.")
    

def update_item_quantity(orders: dict, order_id: int, id: int, new_quantity: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return orders
    
    for item in orders[order_id]["items"]:
        if item["item_id"] == id:
            item["quantity"] = new_quantity
            print(f"Updated {item['name']} is Successfully Changed")
            return orders
    
    print(f"Item ID {id} not found in order {order_id}.")

def remove_item_order(orders: dict, order_id: int, id: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return orders
    
    for item in orders[order_id]["items"]:
        if item["item_id"] == id:
            orders[order_id]["items"].remove(item)
            print(f"Removed {item['name']} from order {order_id}.")
            return orders
    
    print(f"Item ID {id} not found in order {order_id}.")

def view_current_order(orders: dict, order_id: int):
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return
    
    order = orders[order_id]
    print(f"\n--- Order {order_id} ---")
    print(f"Table Number : {order['table_number']}")
    print(f"Customer Name: {order['customer_name']}")
    print(f"Status       : {order['status']}")
    print("Items:")
    
    if not order["items"]:
        print("  No items added yet.")
    else:
        for item in order["items"]:
            print(f"  {item['name']} x{item['quantity']} (₹{item['price']} each)")

def clear_order(orders: dict, order_id: int):
    if order_id in orders:
        orders[order_id]["items"] = []       
        orders[order_id]["status"] = "Paid"  
        print(f"Order {order_id} cleared after payment.")
    else:
        print(f"Order ID {order_id} not found.")
    return orders