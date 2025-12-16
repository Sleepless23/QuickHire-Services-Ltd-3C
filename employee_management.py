from data_employee import employees, save_data

def employee_management():

    while True:
        print("\nEmployee Management: ")
        print("1. Register New Employee")
        print("2. Edit Employee Details")
        print("3. Remove Employee")
        print("4. Show All Employees")
        print("5. Back to Main Menu")

        choice_emp = input("Enter your choice: ")

        if choice_emp == '1':
            print("Registering a new employee:")
            full_name = input("Enter full name: ")
            role = input("Enter role: ")
            department = input("Enter department: ")
            hourly_rate = float(input("Enter hourly rate: "))
            contact = input("Enter contact details: ")

            employee = {
                "Full Name": full_name,
                "Role": role,
                "Department": department,
                "Hourly Rate": hourly_rate,
                "Contact": contact,
                "TimeLogs": [],
                "Allowances": 0.0,
                "Deductions": 0.0
            }
            
            employees.append(employee)
            save_data()
            print(f"Employee {full_name} registered successfully!\n")
            
        elif choice_emp == '2':
            if not employees:
                print("No employees are registered.")
                return

            print("Editing Employee Details:")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}, {emp['Role']}, {emp['Department']}, ${emp['Hourly Rate']}/hr, {emp['Contact']}")

            emp_num = int(input("Enter the number of the employee to edit: "))
            emp_edit = employees[emp_num - 1]

            print("\nWhat do you want to edit?")
            print("1. Full Name")
            print("2. Role")
            print("3. Department")
            print("4. Hourly Rate")
            print("5. Contact Details") 

            choice_edit = input("Enter your choice: ")

            if choice_edit == "1":
                emp_edit['Full Name'] = input("Enter new full name: ")
            elif choice_edit == "2":
                emp_edit['Role'] = input("Enter new role: ")
            elif choice_edit == "3":
                emp_edit['Department'] = input("Enter new department: ")
            elif choice_edit == "4":
                emp_edit['Hourly Rate'] = float(input("Enter new hourly rate: "))
            elif choice_edit == "5":
                emp_edit['Contact'] = input("Enter new contact details: ")
            else:
                print("Invalid option.")
                return

            save_data()
            print(f"\nEmployee '{emp_edit['Full Name']}' updated successfully!\n")

        elif choice_emp == '3':
            if not employees:
                print("No employees are registered.")
                return

            print("Removing an Employee:")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}, {emp['Role']}, {emp['Department']}, ${emp['Hourly Rate']}/hr, {emp['Contact']}" )

            emp_num = int(input("Enter the number of the employee to remove: "))
            emp_rmv = employees[emp_num - 1]

            confirmation = input(f"Are you sure you want to remove {emp_rmv['Full Name']}? (y/n): ").lower()

            if confirmation == 'y':
                employees.pop(emp_num - 1)
                save_data()
                print(f"Employee {emp_rmv['Full Name']} removed successfully!\n")
            else:
                print("Removal cancelled.\n")

        elif choice_emp == '4':
            if not employees:
                print("No employees are registered.")
            else:
                print("Employee List:")
                for emp_num, emp in enumerate(employees, 1):
                    print(f"{emp_num}. {emp['Full Name']} | {emp['Role']} | {emp['Department']} | ${emp['Hourly Rate']}/hr | {emp['Contact']}")

        elif choice_emp == '5':
            return
        
        else:
            print("Invalid choice! Try again.\n")