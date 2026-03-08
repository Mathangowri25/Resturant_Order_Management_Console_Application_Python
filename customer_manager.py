def create_customer(customers: dict, customer_name: str, phone_number: str, table_number: int):
    customer_id = len(customers) + 1
    
    customers[customer_id] = {
        "customer_name": customer_name,
        "phone_number": phone_number,
        "table_number": table_number,
        "orders": []  
    }
    
    print(f"Customer {customer_name} added successfully with ID {customer_id}.")
    return customers

def retrieve_customer_details(customers: dict, customer_id: int):
    if customer_id not in customers:
        print(f"Customer ID {customer_id} not found.")
        return
    
    customer = customers[customer_id]
    print(f"\n--- Customer Details (ID: {customer_id}) ---")
    print(f"Name        : {customer['customer_name']}")
    print(f"Phone Number: {customer['phone_number']}")
    print(f"Table Number: {customer['table_number']}")
    
    if not customer["orders"]:
        print("Orders      : No orders yet.")
    else:
        print("Orders      : ", customer["orders"])
    
    return customer

def update_customer_info(customers: dict, customer_id: int,new_name: str = None,new_phone: str = None,new_table: int = None):
    if customer_id not in customers:
        print(f"Customer ID {customer_id} not found.")
        return customers
    
    customer = customers[customer_id]
    
    if new_name:
        customer["customer_name"] = new_name
    if new_phone:
        customer["phone_number"] = new_phone
    if new_table:
        customer["table_number"] = new_table
    
    print(f"Customer ID {customer_id} updated successfully.")
    return customers

def remove_customer_record(customers: dict, customer_id: int):
    if customer_id not in customers:
        print(f"Customer ID {customer_id} not found.")
        return customers
    
    del customers[customer_id]
    print(f"Customer ID {customer_id} removed successfully. Table is now free.")
    return customers

def link_customer_to_order(customers: dict, orders: dict, customer_id: int, order_id: int):
    if customer_id not in customers:
        print(f"Customer ID {customer_id} not found.")
        return customers, orders
    
    if order_id not in orders:
        print(f"Order ID {order_id} not found.")
        return customers, orders
    
    customers[customer_id]["orders"].append(order_id)
    orders[order_id]["customer_id"] = customer_id
    
    print(f"Customer {customers[customer_id]['customer_name']} linked to Order {order_id}.")
    return customers, orders