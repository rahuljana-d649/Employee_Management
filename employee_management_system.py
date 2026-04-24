import re # regular expression module

# ================= VALIDATOR CLASS ================= #
class Validator:
    def valid_name(self, value):
        if all(ch.isalpha() or ch.isspace() for ch in value):
            return value.strip()
        raise ValueError("Only alphabets and spaces allowed.")

    def valid_number(self, value, field="Number"):  # field is custom name for error message
        if re.fullmatch(r"[1-9][0-9]*", value):
            return int(value)
        raise ValueError(f"{field} must be a positive number.")

    def valid_email(self, email):
        if re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email):
            return email
        raise ValueError("Invalid Email Format.")


# ================= DEPARTMENT CLASS ================= #
class DepartmentManager:
    def __init__(self):   # runs automatically when object is created
        self.departments = []
        self.validator = Validator()   # Creates a Validator object to reuse validation methods

    def create(self):
        try:    # Prevents program crash if user enters wrong input
            name = self.validator.valid_name(input("Department Name: "))
            for d in self.departments:
                if d['name'].lower()==name.lower():
                    print(f"{name} already Exists!")
                    return
            strength = self.validator.valid_number(input("Department Strength: "), "Strength")
            purpose = self.validator.valid_name(input("Department Purpose: "))

            self.departments.append({
                "name": name,
                "strength": strength,
                "purpose": purpose
            })
            print("Department Created Successfully!")

        except ValueError as e:  # Catches validation errors
            print("Error:", e)

    def display(self):
        if not self.departments:
            print("No Departments Found.")
            return

        print("\nDepartments:")
        for i, d in enumerate(self.departments, start=1):
            print(f"{i}. {d['name']} | Strength: {d['strength']} | Purpose: {d['purpose']}")

    def edit(self):
        self.display()
        try:
            index = int(input("Select Department No: ")) - 1
            dept = self.departments[index]

            new_name = input(f"New Name ({dept['name']}): ")
            for d in self.departments:
                if d['name'].lower()==new_name.lower():
                    print(f"{new_name} already Exists!")
                    return
            if new_name.strip():
                dept["name"] = self.validator.valid_name(new_name)

            new_strength = input(f"New Strength ({dept['strength']}): ")
            if new_strength.strip():
                dept["strength"] = self.validator.valid_number(new_strength, "Strength")

            new_purpose = input(f"New Purpose ({dept['purpose']}): ")
            if new_purpose.strip():
                dept["purpose"] = self.validator.valid_name(new_purpose)

            print("Department Updated Successfully!")
        except:
            print("Invalid Selection.")

    def delete(self):
        self.display()
        try:
            index = int(input("Select Department No: ")) - 1
            self.departments.pop(index)
            print("Department Deleted Successfully!")
        except:
            print("Invalid Selection.")


# ================= EMPLOYEE CLASS ================= #
class EmployeeManager:
    def __init__(self):
        self.employees = []
        self.validator = Validator()

    def add(self, departments):
        if not departments:
            print("Create Departments First!")
            return

        try:
            name = self.validator.valid_name(input("Employee Name: "))
            email = self.validator.valid_email(input("Employee Email: "))

            print("\nSelect Department:")
            for i, d in enumerate(departments, start=1):
                print(f"{i}. {d['name']}")

            dept_index = int(input("Enter Department No: ")) - 1
            department = departments[dept_index]["name"]

            hours = self.validator.valid_number(input("Work Hours: "), "Hours")

            self.employees.append({
                "name": name,
                "email": email,
                "department": department,
                "hours": hours
            })

            print("Employee Added Successfully!")

        except:
            print("Invalid Input.")

    def display(self):
        if not self.employees:
            print("No Employees Found.")
            return

        print("\nEmployees:")
        for i, e in enumerate(self.employees, start=1):
            print(f"{i}. {e['name']} | {e['email']} | {e['department']} | {e['hours']} hrs")

    def edit(self, departments):
        self.display()
        try:
            index = int(input("Select Employee No: ")) - 1
            emp = self.employees[index]

            new_name = input(f"New Name ({emp['name']}): ")
            if new_name.strip():
                emp["name"] = self.validator.valid_name(new_name)

            

            new_email = input(f"New Email ({emp['email']}): ")
            if new_email.strip():
                emp["email"] = self.validator.valid_email(new_email)

            print("\nSelect New Department (Press Enter to keep old):")
            for i, d in enumerate(departments, start=1):
                print(f"{i}. {d['name']}")

            dept_input = input(f"Department No ({emp['department']}): ")
            if dept_input.strip():
                dept_index = int(dept_input) - 1
                emp["department"] = departments[dept_index]["name"]

            new_hours = input(f"New Work Hours ({emp['hours']}): ")
            if new_hours.strip():
                emp["hours"] = self.validator.valid_number(new_hours, "Hours")

            print("Employee Updated Successfully!")
        except:
            print("Invalid Selection.")


    def delete(self):
        self.display()
        try:
            index = int(input("Select Employee No: ")) - 1
            self.employees.pop(index)
            print("Employee Deleted Successfully!")
        except:
            print("Invalid Selection.")

    def employees_above_hours(self):
        if not self.employees:
            print("No Employees Available.")
            return

        limit = int(input("Enter Hour Limit: "))
        print("\nEmployees Above Given Hours:")
        for e in self.employees:
            if e["hours"] > limit:
                print(e["name"])

    def total_hours_by_department(self):
        if not self.employees:
            print("No Employees Available.")
            return

        dept_hours = {}
        for e in self.employees:
            dept_hours[e["department"]] = dept_hours.get(e["department"], 0) + e["hours"]

        print("\nTotal Work Hours by Department:")
        for dept, hrs in dept_hours.items():
            print(f"{dept}: {hrs} hrs")


def main():
    department = DepartmentManager()
    employee = EmployeeManager()

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Department Management")
        print("2. Employee Management")
        print("3. Exit")

        try:
            choice = int(input("Enter Choice: "))
        except ValueError:
            print("Invalid Input!")
            continue

        if choice == 1:
            while True:
                print("\n--- Department Management ---")
                print("1. Create")
                print("2. Edit")
                print("3. Delete")
                print("4. Display")
                print("5. Back")

                ch = input("Enter Choice: ")

                if ch == "1":
                    department.create()
                elif ch == "2":
                    department.edit()
                elif ch == "3":
                    department.delete()
                elif ch == "4":
                    department.display()
                elif ch == "5":
                    break
                else:
                    print("Invalid Choice.")

        elif choice == 2:
            while True:
                print("\n--- Employee Management ---")
                print("1. Add")
                print("2. Edit")
                print("3. Delete")
                print("4. Display")
                print("5. Employees Above Work Hours")
                print("6. Total Hours by Department")
                print("7. Back")

                ch = input("Enter Choice: ")

                if ch == "1":
                    employee.add(department.departments) # departments is the list under the departmentManager class
                elif ch == "2":
                    employee.edit(department.departments)
                elif ch == "3":
                    employee.delete()
                elif ch == "4":
                    employee.display()
                elif ch == "5":
                    employee.employees_above_hours()
                elif ch == "6":
                    employee.total_hours_by_department()
                elif ch == "7":
                    break
                else:
                    print("Invalid Choice.")

        elif choice == 3:
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()