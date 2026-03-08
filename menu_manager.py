def display(menu : dict):
    for menu_id,menu_det in menu.items():
        print(menu_id,menu_det["name"],menu_det["price"],menu_det["category"],menu_det["availability"],sep=",")

def add_menu_item(menu : dict,id : int,name : str,price : int,category : str,availability : bool) -> None:
    new_id = max(menu.keys()) + 1
    menu[new_id] = {"name":name,"price":price,"category":category,"availability":availability}

def update_menu(menu : dict,id : int,name : str=None,price : int=None,availability : bool=None):
    if id in menu:
        if name is not None:
            menu[id]["name"] = name
        if price is not None:
            menu[id]["price"] = price
        if availability is not None:
            menu[id]["availability"] = availability
    else:
        print(f"Item ID {id} not found.")

def remove_menu(menu : dict,id : int):
    if id in menu:
        del menu[id]
        print(f"Item {id} removed successfully.")
    else:
        print(f"Item ID {id} not found.")

def search_menu(menu : dict,id : int):
    if id in menu:
        return {id:menu[id]}
    else:
        print(f"Item ID {id} not found.")
        return None
    
def check_item_availability(menu: dict, id: int):
    if id in menu:
        if menu[id].get("availability", False): 
            print(f"Item {id} ({menu[id]['name']}) is available.")
            return True
        else:
            print(f"Sorry, Item {id} ({menu[id]['name']}) is not available.")
            return False
    else:
        print(f"Item ID {id} not found in the menu.")
        return False