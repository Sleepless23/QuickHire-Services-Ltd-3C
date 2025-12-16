import csv
from datetime import datetime
from data_employee import employees

def reporting_generation():
    if not employees:
        print("No employees are registered.")
        return

    while True:
        print("\nReport Generation:")
        print("1. Generate Monthly Payroll Spreadsheet")
        print("2. View Individual Employee History")
        print("3. Generate Overtime Report")
        print("4. Daily Attendance Report")
        print("5. Export Reports (CSV)")
        print("6. Back to Main Menu")

        choose_report = input("Enter your choice: ")

        if choose_report == '1':
            print("\nMonthly Payroll Report:")
            print("-" * 80)
            for emp in employees:
                total_hours = sum(
                    (log['clock_out'] - log['clock_in']).total_seconds() / 3600
                    for log in emp['TimeLogs'] if 'clock_out' in log
                )
                overtime = max(0, total_hours - 160)
                salary = (total_hours - overtime) * emp['Hourly Rate'] + overtime * emp['Hourly Rate'] * 1.5
                net_pay = salary + emp['Allowances'] - emp['Deductions']

                print(f"{emp['Full Name']:20} | Hours: {total_hours:6.2f} | OT: {overtime:5.2f} | Net Pay: ${net_pay:8.2f}")
            print("-" * 80)

        elif choose_report == '2':
            for i, emp in enumerate(employees, 1):
                print(f"{i}. {emp['Full Name']}")
            emp_num = int(input("Select employee: "))
            emp = employees[emp_num - 1]

            print(f"\nHistory for {emp['Full Name']}")
            print("-" * 60)
            for log in emp['TimeLogs']:
                clock_in = log['clock_in']
                clock_out = log.get('clock_out', 'N/A')
                print(f"In: {clock_in} | Out: {clock_out}")
            print(f"Allowances: ${emp['Allowances']}")
            print(f"Deductions: ${emp['Deductions']}")
            print("-" * 60)

        elif choose_report == '3':
            print("\nOvertime Report:")
            print("-" * 60)
            for emp in employees:
                total_hours = sum(
                    (log['clock_out'] - log['clock_in']).total_seconds() / 3600
                    for log in emp['TimeLogs'] if 'clock_out' in log
                )
                overtime = max(0, total_hours - 160)
                if overtime > 0:
                    print(f"{emp['Full Name']:20} | Overtime Hours: {overtime:.2f}")
            print("-" * 60)

        elif choose_report == '4':
            print("\nDaily Attendance Report:")
            print("-" * 80)
            today = datetime.now().date()

            for emp in employees:
                for log in emp['TimeLogs']:
                    if log['clock_in'].date() == today:
                        out_time = log.get('clock_out', 'Not signed out')
                        print(f"{emp['Full Name']:20} | In: {log['clock_in']} | Out: {out_time}")
            print("-" * 80)

        elif choose_report == '5':
            print("Exporting reports to CSV...")

            with open("monthly_payroll.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Name", "Total Hours", "Overtime", "Net Pay"])

                for emp in employees:
                    total_hours = sum(
                        (log['clock_out'] - log['clock_in']).total_seconds() / 3600
                        for log in emp['TimeLogs'] if 'clock_out' in log
                    )
                    overtime = max(0, total_hours - 160)
                    salary = (total_hours - overtime) * emp['Hourly Rate'] + overtime * emp['Hourly Rate'] * 1.5
                    net_pay = salary + emp['Allowances'] - emp['Deductions']

                    writer.writerow([emp['Full Name'], f"{total_hours:.2f}", f"{overtime:.2f}", f"{net_pay:.2f}"])

            with open("attendance_report.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Name", "Clock In", "Clock Out"])

                for emp in employees:
                    for log in emp['TimeLogs']:
                        writer.writerow([
                            emp['Full Name'],
                            log['clock_in'],
                            log.get('clock_out', 'N/A')
                        ])

            print("CSV files created successfully:")
            print("✔ monthly_payroll.csv")
            print("✔ attendance_report.csv")

        elif choose_report == '6':
            return

        else:
            print("Invalid choice. Try again.")