from datetime import datetime
from data_employee import employees, save_data

def attendance_tracker():
    if not employees:
        print("No employees are registered.")
        return

    while True:
        print("\nAttendance Tracker of an Employee:")
        print("1. Sign In")
        print("2. Sign Out")
        print("3. Edit Time Logs (HR Only)")
        print("4. Calculate hour worked per day")
        print("5. Back to Main Menu")

        choose_attendance = input("Enter your choice: ")

        if choose_attendance == '1':
            print("\nSigning In...")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}")

            emp_num = int(input("Enter the number of the employee to sign in: "))
            emp_signin = employees[emp_num - 1]

            in_time = datetime.now()
            emp_signin['TimeLogs'].append({
                "clock_in": in_time
            })

            save_data()
            print(f"{emp_signin['Full Name']} signed in at {in_time}\n")

        elif choose_attendance == '2':
            print("\nSigning Out...")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}")
            
            emp_num = int(input("Enter the number of the employee to sign out: "))
            emp_signout = employees[emp_num - 1]

            out_time = datetime.now()
            
            for time in reversed(emp_signout['TimeLogs']):
                if 'clock_out' not in time:
                    time['clock_out'] = out_time
                    save_data()
                    print(f"{emp_signout['Full Name']} signed out at {out_time}\n")
                    break
            else:
                print("No Sign-in record found for this employee.\n")

        elif choose_attendance == '3':
            print("\nEditing Time Logs...")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Full Name']}")

            emp_num = int(input("Enter the number of the employee to edit time logs: "))
            emp_edit = employees[emp_num - 1]

            if not emp_edit['TimeLogs']:
                print("No time logs found for this employee.\n")
                continue

            log = emp_edit['TimeLogs'][-1]

            print(f"Current log -> In: {log.get('clock_in')}, Out: {log.get('clock_out', 'Not signed out yet')}")
            new_in = input(f"Enter new clock-in time (current: {log.get('clock_in')}) [YYYY-MM-DD HH:MM:SS] or Enter to skip: ")

            if new_in:
                log['clock_in'] = datetime.strptime(new_in, "%Y-%m-%d %H:%M:%S")
            new_out = input(f"Enter new clock-out time (current: {log.get('clock_out')}) [YYYY-MM-DD HH:MM:SS] or Enter to skip: ")

            if new_out:
                log['clock_out'] = datetime.strptime(new_out, "%Y-%m-%d %H:%M:%S")

            save_data()
            print(f"Time log for {emp_edit['Full Name']} updated successfully!\n")

        elif choose_attendance == '4':
            print("\nCalculating Hours Worked...")
            for emp_num, emp in enumerate(employees, 1):
                print(f"{emp_num}. {emp['Fu' \
                'll Name']}")

            emp_num = int(input("Enter the number of the employee to calculate hours worked: "))
            emp_calc = employees[emp_num - 1]

            total_hours = 0
            for log in emp_calc['TimeLogs']:
                if 'clock_out' in log:
                    hours = (log['clock_out'] - log['clock_in']).total_seconds() / 3600
                    total_hours += hours
            print(f"Total hours worked by {emp_calc['Full Name']}: {total_hours:.2f} hours\n")

        elif choose_attendance == '5':
            return
        else:
            print("Invalid choice! Try again.\n")