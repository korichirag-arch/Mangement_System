red="\033[1;31m"
green="\033[1;32m"
gray="\033[1;30m"
yellow="\033[1;33m"
blue="\033[1;34m"
cyan="\033[1;36m"
magenta="\033[1;35m"
reset="\033[0m"
print("\n"+"="*120)
print(green+"Welcome to OOPS Wrapper.\nProgrammed by Chirag Kori. \nThis program is designed to demonstrate the concepts of Object-Oriented Programming (OOPS) in Python..." + reset)
print("="*120+"\n")

class Person:
    def __init__(self, name=None, age=None):
        self.name = name
        self.age = age

    def display(self):
        print(f"{green}Name:{reset} {self.name}")
        print(f"{green}Age:{reset} {self.age}")


class Employee(Person):
    def __init__(self, name=None, age=None, employee_id=None, salary=None):
        # super() call to parent class constructor
        super().__init__(name, age)
        # Encapsulation: Private attributes (__employee_id, __salary)
        self.__employee_id = employee_id
        self.__salary = salary

    # Getter & Setter for employee_id
    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, emp_id):
        self.__employee_id = emp_id

    # Getter & Setter for salary
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    # Method Overriding
    def display(self):
        super().display()
        print(f"{green}Employee ID:{reset} {self.get_employee_id()}")
        print(f"{green}Salary:{reset} ${float(self.get_salary()):.1f}")

    # Destructor
    def __del__(self):
        # Destructor clean-up logic
        pass


class Manager(Employee):
    def __init__(self, name=None, age=None, employee_id=None, salary=None, department=None):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    # Method Overriding
    def display(self):
        super().display()
        print(f"{green}Department: {self.department}{reset}")


class Developer(Employee):
    def __init__(self, name=None, age=None, employee_id=None, salary=None, programming_language=None):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    # Method Overriding
    def display(self):
        super().display()
        print(f"{green}Programming Language: {self.programming_language}{reset}")


def main():
    person_obj = None
    employee_obj = None
    manager_obj = None
    print("="*120)
    print("--- Python OOP Project: Employee Management System ---"+reset)
    print("="*120+"\n")
    while True:
        print("="*120)
        print(cyan+"Choose an operation:-->>"+reset)
        print("="*120+"\n")
        print(f"1.{magenta} Create a Person{reset}")
        print(f"2.{magenta} Create an Employee{reset}")
        print(f"3.{magenta} Create a Manager{reset}")
        print(f"4.{magenta} Show Details{reset}")
        print(f"5.{magenta} Exit{reset}")
        print("="*120)
        choice = input(yellow+"Enter your choice: "+reset)
        print("="*120+"\n")
        if choice == '1':
            name = input(cyan+"\nEnter Name: "+reset)
            age = int(input(cyan+"Enter Age: "+reset))
            person_obj = Person(name, age)
            print(f"\n{green}Person created with name:{reset} {person_obj.name} {green}and age:{reset} {person_obj.age}.")
            print(yellow+"\n--- Choose another operation ---"+reset)

        elif choice == '2':
            name = input(cyan+"\nEnter Name: "+reset)
            age = int(input(cyan+"Enter Age: "+reset))
            emp_id = input(cyan+"Enter Employee ID: "+reset)
            salary = float(input(cyan+"Enter Salary: "+reset))
            employee_obj = Employee(name, age, emp_id, salary)
            print(f"\n{green}Employee created with name:{reset} {employee_obj.name}, {green}age:{reset} {employee_obj.age}, {green}ID:{reset} {employee_obj.get_employee_id()}, and {green}salary:{reset} ${float(employee_obj.get_salary()):.1f}.")
            print(yellow+"\n--- Choose another operation ---"+reset)

        elif choice == '3':
            name = input(cyan+"\nEnter Name: "+reset)
            age = int(input(cyan+"Enter Age: "+reset))
            emp_id = input(cyan+"Enter Employee ID: "+reset)
            salary = float(input(cyan+"Enter Salary: "+reset))
            dept = input(cyan+"Enter Department: "+reset)
            manager_obj = Manager(name, age, emp_id, salary, dept)
            print(f"\n{green}Manager created with name:{reset} {manager_obj.name},{green} age:{reset} {manager_obj.age},{green} ID:{reset} {manager_obj.get_employee_id()},{green} salary:{reset} ${float(manager_obj.get_salary()):.1f},{green} and department: {reset}{manager_obj.department}.")
            print(yellow+"\n--- Choose another operation ---"+reset)

        elif choice == '4':
            print("="*120)
            print(cyan+"Choose details to show: "+reset)
            print("="*120+"\n")
            print(f"1.{magenta} Person{reset}")
            print(f"2.{magenta} Employee{reset}")
            print(f"3.{magenta} Manager{reset}")
            print("="*120)
            detail_choice = input(yellow+"Enter your choice: "+reset)
            print("="*120+"\n")

            if detail_choice == '1':
                if person_obj:
                    print(cyan+"Person Details: \n"+reset)
                    person_obj.display()
                else:
                    print(red+"\nNo Person record found!"+reset)
            elif detail_choice == '2':
                if employee_obj:
                    print(green+"\nEmployee Details:"+reset)
                    employee_obj.display()
                else:
                    print(red+"\nNo Employee record found!"+reset)
            elif detail_choice == '3':
                if manager_obj:
                    print(green+"\nManager Details:"+reset)
                    manager_obj.display()
                else:
                    print(red+"\nNo Manager record found!"+reset)
            else:
                print(red+"\nInvalid choice!"+reset)

            print(yellow+"\n--- Choose another operation ---"+reset)

        elif choice == '5':
            # Cleaning up objects explicitly to trigger destructor behavior
            del person_obj
            del employee_obj
            del manager_obj
            print(green+"\nExiting the system. All resources have been freed.\n"+reset)
            print(yellow+"Goodbye!"+reset)
            break
        else:
            print(red+"\nInvalid choice! Please try again."+reset)

if __name__ == "__main__":
    main()