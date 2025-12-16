from data_employee import employees, save_data


def payroll_generation():
    if not employees:
        print("No employees are registered.")
        return
    
    while True:
        print("\nPayroll Generation:")
        print("1. Monthly Salary Report")
        print("2. Add Allowances/Deductions")
        print("3. Generate Monthly Payroll Summary")
        print("4. Generate Payslips of an Employee")
        print("5. Back to Main Menu")

        choose_payroll = input("Enter your choice: ")

        if choose_payroll == '1':
            for emp in employees:
                total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp['TimeLogs'] if 'clock_out' in log)
                overtime_hours = max(0, total_hours - 160)
                salary = (total_hours - overtime_hours) * emp['Hourly Rate'] + overtime_hours * emp['Hourly Rate'] * 1.5
                print(f"Employee: {emp['Full Name']}, Total Hours: {total_hours:.2f}, Overtime Hours: {overtime_hours:.2f}, Salary: ${salary:.2f}")

        elif choose_payroll == '2':
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}")
            
            emp_num = int(input("Enter the number of the employee to add allowances/deductions: "))
            emp_pay = employees[emp_num - 1]

            allowance = float(input("Enter allowance amount: "))
            deduction = float(input("Enter deduction amount: "))

            emp_pay['Allowances'] += allowance
            emp_pay['Deductions'] += deduction

            print(f"Updated Allowances: ${emp_pay['Allowances']}, Updated Deductions: ${emp_pay['Deductions']}\n")

        elif choose_payroll == '3':
            print("Generating Monthly Payroll Summary...")
            for emp in employees:
                total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp['TimeLogs'] if 'clock_out' in log)
                overtime_hours = max(0, total_hours - 160)
                salary = (total_hours - overtime_hours) * emp['Hourly Rate'] + overtime_hours * emp['Hourly Rate'] * 1.5
                net_pay = salary + emp.get('Allowances', 0) - emp.get('Deductions', 0)
                print(f"Employee: {emp['Full Name']}, Net Pay: ${net_pay:.2f}")
        
        elif choose_payroll == '4':
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}")
            
            print("\nGenerating Payslip...")
            emp_num = int(input("Enter the number of the employee to generate payslip: "))
            emp_payslip = employees[emp_num - 1]

            total_hours = sum((log['clock_out'] - log['clock_in']).total_seconds() / 3600 for log in emp_payslip['TimeLogs'] if 'clock_out' in log)
            overtime_hours = max(0, total_hours - 160)
            salary = (total_hours - overtime_hours) * emp_payslip['Hourly Rate'] + overtime_hours * emp_payslip['Hourly Rate'] * 1.5
            net_pay = salary + emp_payslip.get('Allowances', 0) - emp_payslip.get('Deductions', 0)

            print(f"Payslip for {emp_payslip['Full Name']}:")
            print(f"Total Hours Worked: {total_hours:.2f}")
            print(f"Overtime Hours: {overtime_hours:.2f}")
            print(f"Gross Salary: ${salary:.2f}")
            print(f"Allowances: ${emp_payslip.get('Allowances', 0):.2f}")
            print(f"Deductions: ${emp_payslip.get('Deductions', 0):.2f}")
            print(f"Net Pay: ${net_pay:.2f}\n")