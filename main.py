from menu_manager import display,update_menu,add_menu_item,remove_menu,search_menu,check_item_availability
from order_manager import create_new_order,add_item_order,update_item_quantity,remove_item_order,view_current_order,clear_order
from billing_manager import calculate_item_totals,calculate_subtotal,generate_bill_summary
from customer_manager import create_customer,retrieve_customer_details,update_customer_info,remove_customer_record,link_customer_to_order

def main():
    customers = {}
    orders = {}
    completed_orders = {}
    menu = {
        1: {"name": "Burger", "price": 120,"category":"fast food","availability": True},
        2: {"name": "Pizza", "price": 250,"category":"savory", "availability": True},
        3: {"name": "Pasta", "price": 180,"category":"fast food","availability": True}
    }
    
    while True:
        print("\n--- Restaurant Management System ---")
        print("1. Show Menu")
        print("2. Create Order")
        print("3. View Current Order")
        print("4. Generate Bill")
        print("5. Exit Program")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            while True:
                print("\n--- Menu Managing details ---")
                print("1. Display the Menu")
                print("2. Adding the new item in menu")
                print("3. Changing the menu item")
                print("4. Remove the particular item from the menu")
                print("5. Checking the availability of a menu")
                val = input("Enter your choice of picking : ")

                if val == "1":
                    display(menu)
                elif val == "2":
                    id = int(input("Enter the menu id : "))
                    name = input("Enter the menu name : ")
                    price = int(input("Enter the Price : "))
                    category = input("Enter the Category of a food : ")
                    add_menu_item(menu,id,name,price,category)
                elif val == "3":
                    id = int(input("Enter the menu id : "))
                    name = input("Enter the menu name : ")
                    update_menu(menu,id,name)
                elif val == "4":
                    id = int(input("Enter the menu id : "))
                    remove_menu(menu,id)
                elif val == "5":
                    id = int(input("Enter the menu id : "))
                    search_menu(menu,id)
                elif val == "6":
                    id = int(input("Enter the menu id : "))
                    check_item_availability(menu,id)
                elif choice == "7":
                    print("Exiting Order System. Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")
        
        elif choice == "2":
            while True:
                print("\n--- Order Managing System ---")
                print("1. Create a New Order")
                print("2. Add Item to Order")
                print("3. Update Item Quantity")
                print("4. Remove Item from Order")
                print("5. View Current Order")
                print("6. Clear Order (Payment)")
                print("7. Exit")

                val1 = input("Enter your val1: ")

                if val1 == "1":
                    order_id = int(input("Enter Order ID: "))
                    table_number = int(input("Enter Table Number: "))
                    customer_name = input("Enter Customer Name: ")
                    create_new_order(orders, order_id, table_number, customer_name)

                elif val1 == "2":
                    order_id = int(input("Enter Order ID: "))
                    item_id = int(input("Enter Item ID: "))
                    quantity = int(input("Enter Quantity: "))
                    add_item_order(menu, orders, order_id, item_id, quantity)

                elif val1 == "3":
                    order_id = int(input("Enter Order ID: "))
                    item_id = int(input("Enter Item ID: "))
                    new_quantity = int(input("Enter New Quantity: "))
                    update_item_quantity(orders, order_id, item_id, new_quantity)

                elif val1 == "4":
                    order_id = int(input("Enter Order ID: "))
                    item_id = int(input("Enter Item ID: "))
                    remove_item_order(orders, order_id, item_id)

                elif val1 == "5":
                    order_id = int(input("Enter Order ID: "))
                    view_current_order(orders, order_id)

                elif val1 == "6":
                    order_id = int(input("Enter Order ID: "))
                    clear_order(orders, order_id)

                elif val1 == "7":
                    print("Exiting Order System. Goodbye!")
                    break

                else:
                    print("Invalid choice. Please try again.")
        
        elif choice == "3":
            while True:
                print("\n--- Customer Management System ---")
                print("1. Add New Customer")
                print("2. Retrieve Customer Details")
                print("3. Update Customer Information")
                print("4. Remove Customer Record")
                print("5. Link Customer to Order")
                print("6. Exit")

                val2 = input("Enter your choice: ")

                if val2 == "1":
                    name = input("Enter Customer Name: ")
                    phone = input("Enter Phone Number: ")
                    table = int(input("Enter Table Number: "))
                    create_customer(customers, name, phone, table)

                elif val2 == "2":
                    customer_id = int(input("Enter Customer ID: "))
                    retrieve_customer_details(customers, customer_id)

                elif val2 == "3":
                    customer_id = int(input("Enter Customer ID: "))
                    new_name = input("Enter New Name (leave blank to skip): ")
                    new_phone = input("Enter New Phone (leave blank to skip): ")
                    new_table = input("Enter New Table Number (leave blank to skip): ")
                    new_table = int(new_table) if new_table else None
                    update_customer_info(customers, customer_id, new_name or None, new_phone or None, new_table)

                elif val2 == "4":
                    customer_id = int(input("Enter Customer ID: "))
                    remove_customer_record(customers, customer_id)

                elif val2 == "5":
                    customer_id = int(input("Enter Customer ID: "))
                    order_id = int(input("Enter Order ID: "))
                    link_customer_to_order(customers, orders, customer_id, order_id)

                elif val2 == "6":
                    print("Exiting Customer Management System. Goodbye!")
                    break

                else:
                    print("Invalid choice. Please try again.")
        
        elif choice == "4":
            while True:
                print("\n--- Billing System ---")
                print("1. Calculate Item Totals")
                print("2. Calculate Subtotal")
                print("3. Generate Final Bill Summary")
                print("4. Exit")

                choice = input("Enter your choice: ")

                if choice == "1":
                    order_id = int(input("Enter Order ID: "))
                    calculate_item_totals(orders, order_id)

                elif choice == "2":
                    order_id = int(input("Enter Order ID: "))
                    calculate_subtotal(orders, order_id)

                elif choice == "3":
                    order_id = int(input("Enter Order ID: "))
                    generate_bill_summary(orders, order_id)

                elif choice == "4":
                    print("Exiting Billing System. Goodbye!")
                    break

                else:
                    print("Invalid choice. Please try again.")
        
        elif choice == "5":
            print("Thank you for visiting! Program exiting...")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()