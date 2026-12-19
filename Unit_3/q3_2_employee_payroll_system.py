# Name        : Dommat Abhijay
# Roll Number : RU-25-10435
# Section     : 3-J
# Unit        : 3 - Object-Oriented Programming in Python
# Question    : 3.2 - University Employee & Payroll System

"""Inheritance, method overriding and polymorphism: a monthly payroll report
built from a list of mixed Employee objects."""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<7}{self.name:<18}{self.department:<16}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    HRA_RATE = 0.20
    DA_RATE = 0.10

    def __init__(self, emp_id, name, department, base_salary, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = base_salary * self.HRA_RATE
        self.da = base_salary * self.DA_RATE
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return super().display_info() + f"Base {self.base_salary:,.0f} + HRA {self.hra:,.0f} + DA {self.da:,.0f} + Bonus {self.bonus:,.0f}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{self.hours_worked} hrs x Rs.{self.hourly_rate:,.0f}/hr"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_percent = attendance_percent

    def attendance_factor(self):
        # full stipend at >= 90% attendance, otherwise proportional; below 50% -> nothing
        if self.attendance_percent >= 90:
            return 1.0
        if self.attendance_percent < 50:
            return 0.0
        return self.attendance_percent / 100

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor()

    def display_info(self):
        return super().display_info() + f"Stipend {self.base_salary:,.0f} x attendance factor {self.attendance_factor():.2f}"


def main():
    staff = [
        FullTimeEmployee("E001", "Dr. Anita Rao",   "Computer Sci", 85000, bonus=10000),
        FullTimeEmployee("E002", "Prof. Rahul Jain", "Mathematics",  72000, bonus=6000),
        FullTimeEmployee("E003", "Meera Nair",       "Administration", 38000, bonus=2500),
        PartTimeEmployee("E004", "Sanjay Verma",     "Physics",      800, 60),
        PartTimeEmployee("E005", "Pooja Sharma",     "English",      650, 48),
        Intern("E006", "Karan Mehta",   "Computer Sci", 12000, 95),
        Intern("E007", "Neha Gupta",    "Library",      10000, 72),
        Intern("E008", "Arjun Das",     "Physics",      10000, 40),
    ]

    width = 7 + 18 + 16 + 18 + 48 + 14
    print("=" * width)
    print(f"{'UNIVERSITY MONTHLY PAYROLL REPORT':^{width}}")
    print("=" * width)
    print(f"{'ID':<7}{'Name':<18}{'Department':<16}{'Type':<18}{'Salary Breakdown':<48}{'Net Pay (Rs.)':>14}")
    print("-" * width)

    total = 0
    for emp in staff:                               # polymorphism: same call, different behaviour
        salary = emp.calculate_salary()
        total += salary
        print(f"{emp.display_info():<{width - 14}}{salary:>14,.2f}")

    print("-" * width)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<{width - 14}}{total:>14,.2f}")
    print("=" * width)

    by_type = {}
    for emp in staff:
        by_type[type(emp).__name__] = by_type.get(type(emp).__name__, 0) + emp.calculate_salary()
    print("\nExpenditure by employee type:")
    for kind, amt in by_type.items():
        print(f"  {kind:<18}Rs.{amt:>12,.2f}")


if __name__ == "__main__":
    main()
