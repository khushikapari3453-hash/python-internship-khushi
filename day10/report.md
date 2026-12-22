# Day 10 – Object-Oriented Programming (OOP)

## Topics Covered
1. Classes and Objects
2. `__init__()` Constructor
3. Instance Attributes
4. Methods and `self`
5. Class Variables vs Instance Variables
6. `__str__()` and `__repr__()`
7. Why OOP helps in larger projects
8. List of Objects
9. Finding the Best ROI Campaign

## 1. Classes and Objects
- A class is a blueprint used to create objects.
- An object is an instance of a class.
- Objects contain data and can use methods.

## 2. Constructor (`__init__`)
- `__init__()` is a special method.
- It runs automatically when an object is created.
- It initializes object attributes.

## 3. Instance Attributes
- Instance attributes belong to a particular object.
- They are generally defined using `self` inside the constructor.
- Different objects can have different attribute values.

## 4. Methods and self
- Methods are functions defined inside a class.
- `self` refers to the current object.
- It is used to access instance attributes and methods.

## 5. Class Variables vs Instance Variables

| Class Variables | Instance Variables |
|---|---|
| Shared by all objects | Belong to individual objects |
| Defined inside class | Usually defined using self |
| Common values | Different values |

## 6. `__str__()` and `__repr__()`
- `__str__()` returns a readable string representation of an object.
- `__repr__()` returns a developer-friendly representation of an object.
- `print()` automatically calls `__str__()` when available.

## 7. Why OOP Helps in Larger Projects
1. Code reusability
2. Easy maintenance
3. Better code organization
4. Scalability
5. Supports teamwork
6. Helps manage complex applications

## 8. Practical Programs

### Program 1: Client Class
Created a `Client` class with:
- name
- city
- monthly_fee

Methods:
- `annual_value()` – Calculates annual value.
- `details()` – Displays client details.

### Program 2: Campaign Class
Created a `Campaign` class with:
- name
- platform
- budget
- spend
- revenue

Methods:
- `remaining_budget()` – Calculates remaining budget.
- `roi()` – Calculates Return on Investment.
- `is_over_budget()` – Checks whether spending exceeds the budget.

### Program 3: Three Campaign Objects
- Created three campaign objects.
- Used `__str__()` to display formatted campaign summaries.
- Printed campaign details.

### Program 4: Best ROI Campaign
- Created a list of campaign objects.
- Used `max()` and `lambda` to find the campaign with the highest ROI.
- Printed the best ROI campaign.

## 9. Theory Questions

**Q1. What is self?**

`self` refers to the current object of a class. It is used to access instance variables and methods.

**Q2. Difference between class and object?**

A class is a blueprint used to create objects, while an object is an instance of a class.

**Q3. What does `__init__()` do?**

`__init__()` is a constructor that runs automatically when an object is created and initializes its attributes.

**Q4. What is `__str__()` used for?**

`__str__()` returns a readable string representation of an object when it is printed.
