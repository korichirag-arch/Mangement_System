# Employee Management System (Python OOP Wrapper)

A comprehensive Python command-line project demonstrating Core Object-Oriented Programming (OOP) concepts including Inheritance, Encapsulation, Method Overriding, Method Overloading (simulated), and resource cleanup using Destructors.

---

## 📌 Project Overview

The **Employee Management System** models an organization's workforce by structuring roles into logical hierarchical classes (`Person` -> `Employee` -> `Manager` & `Developer`). It features an interactive, menu-driven command-line interface (CLI) to seamlessly perform CRUD-style operations for different employee types.

---

## ✨ Features & OOP Concepts Implemented

1. **Classes & Objects**: Structured representations for `Person`, `Employee`, `Manager`, and `Developer`.
2. **Inheritance**: 
   - `Employee` inherits basic personal properties (`name`, `age`) from `Person`.
   - `Manager` and `Developer` inherit corporate attributes and functionality from `Employee`.
3. **Encapsulation**:
   - Sensitive fields (`employee_id`, `salary`) are private attributes (`__employee_id`, `__salary`).
   - Managed securely via explicit getter (`get_salary()`) and setter (`set_salary()`) methods.
4. **Method Overriding & `super()`**:
   - The `display()` method is overridden in derived classes to print specialized information while utilizing `super().display()` to reuse parent logic.
5. **Method Overloading**:
   - Simulated using default parameter initialization (`None`) in constructors to support flexible object instantiation.
6. **Destructors & Cleanup**:
   - Implements `__del__()` destructor and explicit memory cleanup (`del`) during exit.
7. **Interactive CLI Menu**:
   - Intuitive text-based interface supporting multi-option selection, real-time feedback, and safety exit routines.

---

## 📂 Project Structure

```text
├── main.py          # Main Python script containing class definitions & menu logic
└── README.md        # Project documentation

+-------------------+
       |      Person       |
       |-------------------|
       | - name: str       |
       | - age: int        |
       +---------+---------+
                 |
                 v
       +-------------------+
       |     Employee      |
       |-------------------|
       | - __employee_id   |
       | - __salary        |
       +----+---------+----+
            |         |
            v         v
+---------------+ +------------------+
|    Manager    | |    Developer     |
|---------------| |------------------|
| - department  | | - prog_language  |
+---------------+ +------------------+
```
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 1

Enter Name: John Doe
Enter Age: 30

Person created with name: John Doe and age: 30.

--- Choose another operation ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

Enter your choice: 2

Enter Name: Jane Smith
Enter Age: 28
Enter Employee ID: E123
Enter Salary: 50000

Employee created with name: Jane Smith, age: 28, ID: E123, and salary: $50000.0.
