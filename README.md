# KFC - Restaurant Management System

## Project Overview

The KFC Restaurant Management System is a Python based application used to help the daily operations of a
fast food restaurant.

This application helps the restaurant team to manage orders, calculate bills, generate customer receipts, save order
history and monitor daily sales.

This is an educational project developed for my Python Programming subject at GISMA University of Applied Sciences.

## Features

- Display a food menu containing 15 items.
- Create new customer orders.
- Add and remove food items.
- Calculate order totals automatically.
- Generate customer receipts.
- Support Cash, UPI and Card payment selection.
- Generate unique order IDs.
- Save completed orders in CSV files.
- View previous order history.
- Calculate daily sales.
- Handle invalid user inputs.

## Technologies Used

- Python 3
- Visual Studio Code
- CSV file storage
- Object Oriented Programming (OOP)

## Project Structure

```text
Python_Res/
├── data/
│   ├── menu.csv
│   └── orders.csv
├── billing.py
├── main.py
├── menu.py
├── order.py
├── restaurant.py
└── README.md
```

## File Descriptions

| File | Description |
|------|-------------|
| main.py | Controls the main application and user interaction |
| menu.py | Loads and displays food items |
| order.py | Manages customer orders |
| billing.py | Handles billing and receipt generation |
| restaurant.py | Manages restaurant operations and sales |
| menu.csv | Stores food items, categories and prices |
| orders.csv | Stores completed customer orders |
| README.md | Provides project documentation |

## Installation

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code.
4. Open a terminal in the project directory.

No additional third-party libraries are required.

## How to Run

Run the following command from the project directory:

```bash
python main.py
```

## Example Usage

1. Select option 1 to display the food menu.
2. Select option 2 to create a new order.
3. Select option 3 to add food items.
4. Enter item ID 101.
5. Enter quantity 2.
6. Select option 5 to view the current order.
7. Select option 6 to complete checkout.
8. Choose a payment method.

Press Enter whenever prompted to continue.



## Programming Concepts

- Classes and objects
- Methods and constructors
- Conditional statements
- For and while loops
- Dictionaries and lists
- File handling
- Exception handling
- Modules and imports
- Functions

## Data Storage

The application uses CSV files for data storage.
Food information is loaded from menu.csv, while completed
orders are saved in orders.csv for future reference.

## Limitations

- The application uses a command line interface.
- Payment processing is simulated.
- The system is designed for single-user operation.
- Menu items and prices are illustrative.

## Author

Name: Adwaid Sreeletha Anil
Student ID: GH1058089
Module: B100 - Introduction to Computer Programming with Python
University: GISMA University of Applied Sciences

## Disclaimer

This project is an independent educational simulation.It is not affiliated with KFC.