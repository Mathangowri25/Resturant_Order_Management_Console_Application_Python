# 🍽️ Restaurant Order Management System (Python Console Application)

## 📌 Project Overview

The **Restaurant Order Management System** is a **Python-based console application** designed to simulate a simple restaurant ordering process.
The system allows users to view the restaurant menu, place orders, calculate bills, manage customer information, and store order history.

This project demonstrates the use of **modular programming**, **data structures**, and **basic system architecture** in Python.

---

## 🎯 Objectives

* Manage restaurant menu items
* Allow customers to place orders
* Calculate the total bill including taxes and discounts
* Store customer information
* Maintain a record of completed orders

---

## 🧠 Features

### 📋 Menu Management

* Display available food items
* Add new menu items
* Update item prices
* Remove menu items

### 🛒 Order Management

* Create a new order
* Add items to the order
* Update item quantities
* Remove items from the order
* View the current order

### 💳 Billing System

* Calculate item totals
* Generate subtotal
* Generate final bill summary

### 👤 Customer Management

* Store customer details
* Assign table numbers
* Link customers with orders

---

## 🏗️ Project Structure

```
restaurant-order-system/
│
├── main.py
├── menu_manager.py
├── order_manager.py
├── billing_manager.py
├── customer_manager.py
├── history_manager.py
│
├── data/
│   ├── menu_data.json
│   └── orders.txt
│
└── README.md
```

---

## 🔄 System Workflow

1. Start the program
2. Display the main menu
3. User selects an option
4. System performs the selected action
5. Return to the main menu
6. Exit the program when finished

### Workflow Diagram

```
Start
  |
Display Main Menu
  |
User Choice
  |
  ├── Show Menu
  ├── Create Order
  ├── View Current Order
  ├── Generate Bill
  ├── View Order History
  └── Exit
```

---

## 📊 Data Structures Used

| Component | Data Structure |
| --------- | -------------- |
| Menu      | Dictionary     |
| Orders    | List           |
| Customers | Dictionary     |

---

## 🧰 Technologies Used

* **Python 3**
* **Console / Terminal Interface**
* **File Handling**
* **Modular Programming**

---

## 🚀 How to Run the Project

1. Clone the repository

```
git clone <repository-url>
```

2. Navigate to the project directory

```
cd restaurant-order-system
```

3. Run the program

```
python main.py
```

---

## 📚 Learning Outcomes

This project helps demonstrate:

* Python modular architecture
* Data structure usage
* Basic system design
* File handling
* Program flow control

---

## 🔮 Future Improvements

* Add a graphical user interface (GUI)
* Implement a database (SQLite or MySQL)
* Add authentication for admin access
* Generate daily sales reports
* Add table reservation functionality

---

## 👨‍💻 Author

Developed as a **Python practice project** for learning modular programming and system design.
