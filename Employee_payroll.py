from datetime import datetime
import ast
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    @abstractmethod
    def to_dict(self):
        pass

class Employee(BaseEmployee):
    def __init__(self, name, year_of_joining, department):
        self._name = name
        self._year_of_joining = year_of_joining
        self._department = department

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def year_of_joining(self):
        return self._year_of_joining

    @year_of_joining.setter
    def year_of_joining(self, value):
        self._year_of_joining = value

    @property
    def department(self):
        return self._department

    @department.setter
    def department(self, value):
        self._department = value

    def to_dict(self):
        return {"Name": self._name, "Year of Joining": self._year_of_joining, "Department": self._department}


class EmployeePayrollSystem:
    def __init__(self):
        f = open("employee_payroll.txt", "a+")
        f.close()
        self.yr = int(datetime.now().year)
        self.search_name = ""
        self.exp = 0
        self.salary = 30000
        self.expbonus = 0

    def showrecords(self):
        f = open("employee_payroll.txt")
        a = f.read()
        print(a)
        f.close()

    def addemp(self):
        f = open("employee_payroll.txt", "a+")
        while True:
            try:
                name = input("Enter Employee name:")
                yr_input = int(input("Enter Year of joining:"))
                dep = input("Enter department:")
                break
            except ValueError: 
                print("Try again")
        
        emp = Employee(name, yr_input, dep)
        d = emp.to_dict()
        
        f.write(str(d) + "\n")
        f.flush()
        f.close()

    def calsal(self):
        f = open("employee_payroll.txt", "a+")
        f.seek(0)
        l = f.readlines()
        f.close()
        while True:
            try:
                self.search_name = input("Enter the employee name to calculate salary: ").strip()
                break
            except ValueError:
                print("Only String allowed")
        found = False
        
        for line in l:
            if line.strip():
                emp_data = ast.literal_eval(line.strip())
                # Fixed: Lowercased both sides for case-insensitive matching
                if emp_data["Name"].lower() == self.search_name.lower():
                    found = True
                    self.exp = self.yr - emp_data["Year of Joining"]
                    self.salary = 30000
                    self.expbonus = self.exp * 2000
                    total_salary = self.salary + self.expbonus
                    print("\n--- Salary Details for " + str(emp_data['Name']) + " ---")
                    print("Department:", emp_data['Department'])
                    print("Years of Service:", self.exp, "years")
                    print("Calculated Salary: " + str(total_salary))
                    break
                    
        if not found:
            print("Employee not found.")
            return "Unavailable"
        
        return total_salary

    def genpayslip(self): 
        self.salary = 30000
        total_salary = self.calsal()
        if total_salary == "Unavailable":
            print("PAYSLIP GENERATION FAILED")
            return
        a = self.search_name + ".txt"
        b = (
            "-------PaySlip of {}---------\n"
            " For the Year of {}\n"
            " Base Salary: {}\n"
            " Experience Bonus ({} years x 2000): {}\n"
            " Total sal calculated to be {}"
        ).format(self.search_name, self.yr, self.salary, self.exp, self.expbonus, total_salary)
        m = open(a, "w")
        m.write(b)
        m.close()
        print("PAYSLIP GENERATED SUCCSESSFULLY")


if __name__ == "__main__":
    eps = EmployeePayrollSystem()
    while True:
        print('''\nEMPLOYEE PAYROLL SYSTEM
* 1 to see records
* 2 to add records
* 3 to calculate salary
* 4 to generate payslip
* 5 to exit program''')
        
        try:
            choice = int(input("Enter your option (1-5): "))
            if choice == 1:
                eps.showrecords()
            elif choice == 2:
                eps.addemp()
            elif choice == 3:
                eps.calsal()
            elif choice == 4:
                 eps.genpayslip()
            elif choice == 5:
                print("Thank you for using the system. Goodbye!")
                break
            else:
                print("Invalid option. Please choose between 1 and 5.")
        except ValueError:
            print("Please enter a valid number selection.")
        finally:
            print('''*****************************************************************************************************************************
            
            
            ''')
