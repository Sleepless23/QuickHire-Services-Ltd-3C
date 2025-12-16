#this only of a prototype system - it is based only the things should be added or implemented features...


# import csv
# import json
# import os
# from datetime import datetime

# employees = []
# DATA_FILE = "employees_data.json"

# def save_data():
#     """Save employees data to JSON file."""
#     with open(DATA_FILE, "w") as file:
#         json.dump(employees, file, default=str, indent=4)

# def load_data():
#     """Load employees data from JSON file."""
#     global employees
#     if not os.path.exists(DATA_FILE):
#         return

#     with open(DATA_FILE, "r") as file:
#         employees = json.load(file)

#     # Convert datetime strings back to datetime objects
#     for emp in employees:
#         for log in emp.get("TimeLogs", []):
#             log["clock_in"] = datetime.fromisoformat(log["clock_in"])
#             if "clock_out" in log and log["clock_out"]:
#                 log["clock_out"] = datetime.fromisoformat(log["clock_out"])

# def employee_management():

#     while True:
#         print("\nEmployee Management: ")
#         print("1. Register New Employee")
#         print("2. Edit Employee Details")
#         print("3. Remove Employee")
#         print("4. Show All Employees")
#         print("5. Back to Main Menu")

#         choice_emp = input("Enter your choice: ")

#         if choice_emp == '1':
#             print("Registering a new employee:")
#             full_name = input("Enter full name: ")
#             role = input("Enter role: ")
#             department = input("Enter department: ")
#             hourly_rate = float(input("Enter hourly rate: "))
#             contact = input("Enter contact details: ")

#             employee = {
#                 "Full Name": full_name,
#                 "Role": role,
#                 "Department": department,
#                 "Hourly Rate": hourly_rate,
#                 "Contact": contact,
#                 "TimeLogs": [],
#                 "Allowances": 0.0,
#                 "Deductions": 0.0
#             }
            
#             employees.append(employee)
#             save_data()
#             print(f"Employee {full_name} registered successfully!\n")
            
#         elif choice_emp == '2':
#             if not employees:
#                 print("No employees are registered.")
#                 return

#             print("Editing Employee Details:")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}, {emp['Role']}, {emp['Department']}, ${emp['Hourly Rate']}/hr, {emp['Contact']}")

#             emp_num = int(input("Enter the number of the employee to edit: "))
#             emp_edit = employees[emp_num - 1]

#             print("\nWhat do you want to edit?")
#             print("1. Full Name")
#             print("2. Role")
#             print("3. Department")
#             print("4. Hourly Rate")
#             print("5. Contact Details") 

#             choice_edit = input("Enter your choice: ")

#             if choice_edit == "1":
#                 emp_edit['Full Name'] = input("Enter new full name: ")
#             elif choice_edit == "2":
#                 emp_edit['Role'] = input("Enter new role: ")
#             elif choice_edit == "3":
#                 emp_edit['Department'] = input("Enter new department: ")
#             elif choice_edit == "4":
#                 emp_edit['Hourly Rate'] = float(input("Enter new hourly rate: "))
#             elif choice_edit == "5":
#                 emp_edit['Contact'] = input("Enter new contact details: ")
#             else:
#                 print("Invalid option.")
#                 return

#             save_data()
#             print(f"\nEmployee '{emp_edit['Full Name']}' updated successfully!\n")

#         elif choice_emp == '3':
#             if not employees:
#                 print("No employees are registered.")
#                 return

#             print("Removing an Employee:")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}, {emp['Role']}, {emp['Department']}, ${emp['Hourly Rate']}/hr, {emp['Contact']}" )

#             emp_num = int(input("Enter the number of the employee to remove: "))
#             emp_rmv = employees[emp_num - 1]

#             confirmation = input(f"Are you sure you want to remove {emp_rmv['Full Name']}? (y/n): ").lower()

#             if confirmation == 'y':
#                 employees.pop(emp_num - 1)
#                 save_data()
#                 print(f"Employee {emp_rmv['Full Name']} removed successfully!\n")
#             else:
#                 print("Removal cancelled.\n")

#         elif choice_emp == '4':
#             if not employees:
#                 print("No employees are registered.")
#             else:
#                 print("Employee List:")
#                 for emp_num, emp in enumerate(employees, 1):
#                     print(f"{emp_num}. {emp['Full Name']} | {emp['Role']} | {emp['Department']} | ${emp['Hourly Rate']}/hr | {emp['Contact']}")

#         elif choice_emp == '5':
#             return
        
#         else:
#             print("Invalid choice! Try again.\n")

# def attendance_tracker():
#     if not employees:
#         print("No employees are registered.")
#         return

#     while True:
#         print("\nAttendance Tracker of an Employee:")
#         print("1. Sign In")
#         print("2. Sign Out")
#         print("3. Edit Time Logs (HR Only)")
#         print("4. Calculate hour worked per day")
#         print("5. Back to Main Menu")

#         choose_attendance = input("Enter your choice: ")

#         if choose_attendance == '1':
#             print("\nSigning In...")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")

#             emp_num = int(input("Enter the number of the employee to sign in: "))
#             emp_signin = employees[emp_num - 1]

#             in_time = datetime.now()
#             emp_signin['TimeLogs'].append({
#                 "clock_in": in_time
#             })

#             save_data()
#             print(f"{emp_signin['Full Name']} signed in at {in_time}\n")

#         elif choose_attendance == '2':
#             print("\nSigning Out...")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")
            
#             emp_num = int(input("Enter the number of the employee to sign out: "))
#             emp_signout = employees[emp_num - 1]

#             out_time = datetime.now()
            
#             for time in reversed(emp_signout['TimeLogs']):
#                 if 'clock_out' not in time:
#                     time['clock_out'] = out_time
#                     save_data()
#                     print(f"{emp_signout['Full Name']} signed out at {out_time}\n")
#                     break
#             else:
#                 print("No Sign-in record found for this employee.\n")

#         elif choose_attendance == '3':
#             print("\nEditing Time Logs...")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")

#             emp_num = int(input("Enter the number of the employee to edit time logs: "))
#             emp_edit = employees[emp_num - 1]

#             if not emp_edit['TimeLogs']:
#                 print("No time logs found for this employee.\n")
#                 continue

#             log = emp_edit['TimeLogs'][-1]

#             print(f"Current log -> In: {log.get('clock_in')}, Out: {log.get('clock_out', 'Not signed out yet')}")
#             new_in = input(f"Enter new clock-in time (current: {log.get('clock_in')}) [YYYY-MM-DD HH:MM:SS] or Enter to skip: ")

#             if new_in:
#                 log['clock_in'] = datetime.strptime(new_in, "%Y-%m-%d %H:%M:%S")
#             new_out = input(f"Enter new clock-out time (current: {log.get('clock_out')}) [YYYY-MM-DD HH:MM:SS] or Enter to skip: ")

#             if new_out:
#                 log['clock_out'] = datetime.strptime(new_out, "%Y-%m-%d %H:%M:%S")

#             save_data()
#             print(f"Time log for {emp_edit['Full Name']} updated successfully!\n")

#         elif choose_attendance == '4':
#             print("\nCalculating Hours Worked...")
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")

#             emp_num = int(input("Enter the number of the employee to calculate hours worked: "))
#             emp_calc = employees[emp_num - 1]

#             total_hours = 0
#             for log in emp_calc['TimeLogs']:
#                 if 'clock_out' in log:
#                     hours = (log['clock_out'] - log['clock_in']).total_seconds() / 3600
#                     total_hours += hours
#             print(f"Total hours worked by {emp_calc['Full Name']}: {total_hours:.2f} hours\n")

#         elif choose_attendance == '5':
#             return
#         else:
#             print("Invalid choice! Try again.\n")

# def payroll_generation():
#     if not employees:
#         print("No employees are registered.")
#         return
    
#     while True:
#         print("\nPayroll Generation:")
#         print("1. Monthly Salary Report")
#         print("2. Add Allowances/Deductions")
#         print("3. Generate Monthly Payroll Summary")
#         print("4. Generate Payslips of an Employee")
#         print("5. Back to Main Menu")

#         choose_payroll = input("Enter your choice: ")

#         if choose_payroll == '1':
#             for emp in employees:
#                 total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp['TimeLogs'] if 'clock_out' in log)
#                 overtime_hours = max(0, total_hours - 160)
#                 salary = (total_hours - overtime_hours) * emp['Hourly Rate'] + overtime_hours * emp['Hourly Rate'] * 1.5
#                 print(f"Employee: {emp['Full Name']}, Total Hours: {total_hours:.2f}, Overtime Hours: {overtime_hours:.2f}, Salary: ${salary:.2f}")

#         elif choose_payroll == '2':
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")
            
#             emp_num = int(input("Enter the number of the employee to add allowances/deductions: "))
#             emp_pay = employees[emp_num - 1]

#             allowance = float(input("Enter allowance amount: "))
#             deduction = float(input("Enter deduction amount: "))

#             emp_pay['Allowances'] += allowance
#             emp_pay['Deductions'] += deduction

#             print(f"Updated Allowances: ${emp_pay['Allowances']}, Updated Deductions: ${emp_pay['Deductions']}\n")

#         elif choose_payroll == '3':
#             print("Generating Monthly Payroll Summary...")
#             for emp in employees:
#                 total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp['TimeLogs'] if 'clock_out' in log)
#                 overtime_hours = max(0, total_hours - 160)
#                 salary = (total_hours - overtime_hours) * emp['Hourly Rate'] + overtime_hours * emp['Hourly Rate'] * 1.5
#                 net_pay = salary + emp.get('Allowances', 0) - emp.get('Deductions', 0)
#                 print(f"Employee: {emp['Full Name']}, Net Pay: ${net_pay:.2f}")
        
#         elif choose_payroll == '4':
#             for emp_num, emp in enumerate(employees, 1):
#                 print(f"{emp_num}. {emp['Full Name']}")
            
#             print("\nGenerating Payslip...")
#             emp_num = int(input("Enter the number of the employee to generate payslip: "))
#             emp_payslip = employees[emp_num - 1]

#             total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp_payslip['TimeLogs'] if 'clock_out' in log)
#             overtime_hours = max(0, total_hours - 160)
#             salary = (total_hours - overtime_hours) * emp_payslip['Hourly Rate'] + overtime_hours * emp_payslip['Hourly Rate'] * 1.5
#             net_pay = salary + emp_payslip.get('Allowances', 0) - emp_payslip.get('Deductions', 0)

#             print(f"Payslip for {emp_payslip['Full Name']}:")
#             print(f"Total Hours Worked: {total_hours:.2f}")
#             print(f"Overtime Hours: {overtime_hours:.2f}")
#             print(f"Gross Salary: ${salary:.2f}")
#             print(f"Allowances: ${emp_payslip.get('Allowances', 0):.2f}")
#             print(f"Deductions: ${emp_payslip.get('Deductions', 0):.2f}")
#             print(f"Net Pay: ${net_pay:.2f}\n")

# def reporting():
#     if not employees:
#         print("No employees are registered.")
#         return

#     while True:
#         print("\nReport Generation:")
#         print("1. Generate Monthly Payroll Spreadsheet")
#         print("2. View Individual Employee History")
#         print("3. Generate Overtime Report")
#         print("4. Daily Attendance Report")
#         print("5. Export Reports (CSV)")
#         print("6. Back to Main Menu")

#         choose_report = input("Enter your choice: ")

#         if choose_report == '1':
#             print("\nMonthly Payroll Report:")
#             print("-" * 80)
#             for emp in employees:
#                 total_hours = sum(
#                     (log['clock_out'] - log['clock_in']).total_seconds() / 3600
#                     for log in emp['TimeLogs'] if 'clock_out' in log
#                 )
#                 overtime = max(0, total_hours - 160)
#                 salary = (total_hours - overtime) * emp['Hourly Rate'] + overtime * emp['Hourly Rate'] * 1.5
#                 net_pay = salary + emp['Allowances'] - emp['Deductions']

#                 print(f"{emp['Full Name']:20} | Hours: {total_hours:6.2f} | OT: {overtime:5.2f} | Net Pay: ${net_pay:8.2f}")
#             print("-" * 80)

#         elif choose_report == '2':
#             for i, emp in enumerate(employees, 1):
#                 print(f"{i}. {emp['Full Name']}")
#             emp_num = int(input("Select employee: "))
#             emp = employees[emp_num - 1]

#             print(f"\nHistory for {emp['Full Name']}")
#             print("-" * 60)
#             for log in emp['TimeLogs']:
#                 clock_in = log['clock_in']
#                 clock_out = log.get('clock_out', 'N/A')
#                 print(f"In: {clock_in} | Out: {clock_out}")
#             print(f"Allowances: ${emp['Allowances']}")
#             print(f"Deductions: ${emp['Deductions']}")
#             print("-" * 60)

#         elif choose_report == '3':
#             print("\nOvertime Report:")
#             print("-" * 60)
#             for emp in employees:
#                 total_hours = sum(
#                     (log['clock_out'] - log['clock_in']).total_seconds() / 3600
#                     for log in emp['TimeLogs'] if 'clock_out' in log
#                 )
#                 overtime = max(0, total_hours - 160)
#                 if overtime > 0:
#                     print(f"{emp['Full Name']:20} | Overtime Hours: {overtime:.2f}")
#             print("-" * 60)

#         elif choose_report == '4':
#             print("\nDaily Attendance Report:")
#             print("-" * 80)
#             today = datetime.now().date()

#             for emp in employees:
#                 for log in emp['TimeLogs']:
#                     if log['clock_in'].date() == today:
#                         out_time = log.get('clock_out', 'Not signed out')
#                         print(f"{emp['Full Name']:20} | In: {log['clock_in']} | Out: {out_time}")
#             print("-" * 80)

#         elif choose_report == '5':
#             print("Exporting reports to CSV...")

#             with open("monthly_payroll.csv", "w", newline="") as file:
#                 writer = csv.writer(file)
#                 writer.writerow(["Name", "Total Hours", "Overtime", "Net Pay"])

#                 for emp in employees:
#                     total_hours = sum(
#                         (log['clock_out'] - log['clock_in']).total_seconds() / 3600
#                         for log in emp['TimeLogs'] if 'clock_out' in log
#                     )
#                     overtime = max(0, total_hours - 160)
#                     salary = (total_hours - overtime) * emp['Hourly Rate'] + overtime * emp['Hourly Rate'] * 1.5
#                     net_pay = salary + emp['Allowances'] - emp['Deductions']

#                     writer.writerow([emp['Full Name'], f"{total_hours:.2f}", f"{overtime:.2f}", f"{net_pay:.2f}"])

#             # Attendance CSV
#             with open("attendance_report.csv", "w", newline="") as file:
#                 writer = csv.writer(file)
#                 writer.writerow(["Name", "Clock In", "Clock Out"])

#                 for emp in employees:
#                     for log in emp['TimeLogs']:
#                         writer.writerow([
#                             emp['Full Name'],
#                             log['clock_in'],
#                             log.get('clock_out', 'N/A')
#                         ])

#             print("CSV files created successfully:")
#             print("✔ monthly_payroll.csv")
#             print("✔ attendance_report.csv")

#         # 6. Back
#         elif choose_report == '6':
#             return

#         else:
#             print("Invalid choice. Try again.")



# def menu():
    
#     while True:
#         print("\nWelcome to Attendance & Payroll Management System - Group 1!")
#         print("1. Employee Management")
#         print("2. Attendance & Time Tracking")
#         print("3. Payroll Generation")
#         print("4. Report Generation")
#         print("5. Exit")

#         choice = input("Select an option: ")

#         if choice == '1':
#             employee_management()
        
#         elif choice == '2':
#             attendance_tracker()
        
#         elif choice == '3':
#             payroll_generation()

        
#         elif choice == '4':
#             reporting()
        
#         elif choice == '5':
#             print("Exiting... Goodbye!")
#             break
#         else:
#             print("Invalid choice! Try again.")

# load_data()
# menu()