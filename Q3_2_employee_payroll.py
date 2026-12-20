# Name: Vinnet Kumar Vaishnav
# ERP ID: RU-25-11604
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<16} {self.department:<14} Rs. {self.calculate_salary():,.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = max(0, min(1, attendance_factor))

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, hra=6000, da=3000, bonus=2000),
        PartTimeEmployee("E102", "Meera", "Support", 250, 60),
        Intern("E103", "Kabir", "IT", 12000, 0.90),
        FullTimeEmployee("E104", "Diya", "HR", 28000, hra=5600, da=2800, bonus=1500)
    ]
    print(f"{'ID':<8} {'Name':<16} {'Department':<14} Monthly Salary")
    print("-" * 62)
    for employee in employees:
        print(employee.display_info())
    total = sum(employee.calculate_salary() for employee in employees)
    print("-" * 62)
    print(f"Total monthly payroll: Rs. {total:,.2f}")

if __name__ == "__main__":
    main()
