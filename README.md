# 🚗 Car Rental System (OOP • Python)

A clean **Object-Oriented Car Rental System** built in Python.  
Demonstrates **Encapsulation**, **Inheritance**, **Polymorphism**, and **Abstraction** through real-world entities — `Customer`, `Vehicle`, `Car`, `Reservation`, and `Rental`.

---

## 🧠 Project Overview

This project models how a real car rental company operates, including:
- Registering customers and vehicles  
- Managing reservations and rentals  
- Tracking fuel levels, odometer readings, and late fees  
- Calculating total charges automatically  

All code is organized into separate classes and modules for clarity and reusability.

---

## 🧩 OOP Concepts Demonstrated

| Concept | Example in Project |
|----------|--------------------|
| **Encapsulation** | Private attributes with property getters/setters |
| **Inheritance** | `Car` inherits from `Vehicle`, `Customer` inherits from `Person` |
| **Polymorphism** | Shared methods like `vehicle_type()` across subclasses |
| **Abstraction** | Abstract base classes (`Vehicle`, `Person`) enforce structure |

---

## 🗂️ Folder Structure

car-rental-system/
│
├── src/
│ ├── enums.py
│ ├── person.py
│ ├── customer.py
│ ├── vehicle.py
│ ├── car.py
│ ├── reservation.py
│ └── rental.py
│
├── examples/
│ └── main.py
│
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore


---

## 🚀 Run Instructions

```bash
git clone https://github.com/DariAdams/car-rental-system.git
cd car-rental-system
python src/main.py

👨‍💻 Author

Samarth Gojra