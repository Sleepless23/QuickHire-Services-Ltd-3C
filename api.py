import json
import csv
from datetime import datetime, date

# Global data structures
employees = {}  # {id: {'name': str, 'role': str, 'department': str, 'hourly_rate': float, 'contact': str}}
attendance = {}  # {emp_id: {date_str: {'in': time_str, 'out': time_str}}}

# File paths
EMPLOYEES_FILE = 'employees.json'
ATTENDANCE_FILE = 'attendance.json'

def load_data():
    global employees, attendance
    try:
        with open(EMPLOYEES_FILE, 'r') as f:
            employees = json.load(f)
    except FileNotFoundError:
        employees = {}
    try:
        with open(ATTENDANCE_FILE, 'r') as f:
            attendance = json.load(f)
    except FileNotFoundError:
        attendance = {}

def save_data():
    with open(EMPLOYEES_FILE, 'w') as f:
        json.dump(employees, f, indent=4)
    with open(ATTENDANCE_FILE, 'w') as f:
        json.dump(attendance, f, indent=4)

def add_employee():
    emp_id = input("Enter employee ID: ")
    if emp_id in employees:
        print("Employee ID already exists.")
        return
    name = input("Enter full name: ")
    role = input("Enter role: ")
    department = input("Enter department: ")
    hourly_rate = float(input("Enter hourly rate: "))
    contact = input("Enter contact details: ")
    employees[emp_id] = {
        'name': name,
        'role': role,
        'department': department,
        'hourly_rate': hourly_rate,
        'contact': contact
    }
    print("Employee added successfully.")

def edit_employee():
    emp_id = input("Enter employee ID to edit: ")
    if emp_id not in employees:
        print("Employee not found.")
        return
    print("Current details:", employees[emp_id])
    name = input("Enter new full name (leave blank to keep): ")
    if name: employees[emp_id]['name'] = name
    role = input("Enter new role (leave blank to keep): ")
    if role: employees[emp_id]['role'] = role
    department = input("Enter new department (leave blank to keep): ")
    if department: employees[emp_id]['department'] = department
    hourly_rate = input("Enter new hourly rate (leave blank to keep): ")
    if hourly_rate: employees[emp_id]['hourly_rate'] = float(hourly_rate)
    contact = input("Enter new contact (leave blank to keep): ")
    if contact: employees[emp_id]['contact'] = contact
    print("Employee updated successfully.")

def delete_employee():
    emp_id = input("Enter employee ID to delete: ")
    if emp_id in employees:
        del employees[emp_id]
        if emp_id in attendance:
            del attendance[emp_id]
        print("Employee deleted successfully.")
    else:
        print("Employee not found.")

def sign_in():
    emp_id = input("Enter employee ID: ")
    if emp_id not in employees:
        print("Employee not found.")
        return
    today = str(date.today())
    if emp_id not in attendance:
        attendance[emp_id] = {}
    if today in attendance[emp_id]:
        print("Already signed in today.")
        return
    now = datetime.now().strftime("%H:%M:%S")
    attendance[emp_id][today] = {'in': now, 'out': None}
    print(f"Signed in at {now}.")

def sign_out():
    emp_id = input("Enter employee ID: ")
    if emp_id not in employees:
        print("Employee not found.")
        return
    today = str(date.today())
    if emp_id not in attendance or today not in attendance[emp_id] or attendance[emp_id][today]['out']:
        print("Not signed in today or already signed out.")
        return
    now = datetime.now().strftime("%H:%M:%S")
    attendance[emp_id][today]['out'] = now
    print(f"Signed out at {now}.")

def calculate_hours(emp_id, date_str):
    if emp_id not in attendance or date_str not in attendance[emp_id]:
        return 0
    entry = attendance[emp_id][date_str]
    if not entry['out']:
        return 0
    in_time = datetime.strptime(entry['in'], "%H:%M:%S")
    out_time = datetime.strptime(entry['out'], "%H:%M:%S")
    hours = (out_time - in_time).total_seconds() / 3600
    return round(hours, 2)

def generate_payroll():
    month = input("Enter month (YYYY-MM): ")
    payroll = {}
    for emp_id, emp_data in employees.items():
        total_hours = 0
        overtime_hours = 0
        for date_str in attendance.get(emp_id, {}):
            if date_str.startswith(month):
                hours = calculate_hours(emp_id, date_str)
                total_hours += hours
                if hours > 8:
                    overtime_hours += hours - 8
        regular_hours = total_hours - overtime_hours
        salary = regular_hours * emp_data['hourly_rate'] + overtime_hours * emp_data['hourly_rate'] * 1.5  # Assuming 1.5x for overtime
        payroll[emp_id] = {
            'name': emp_data['name'],
            'regular_hours': regular_hours,
            'overtime_hours': overtime_hours,
            'salary': round(salary, 2)
        }
    # Save payroll to CSV
    with open(f'payroll_{month}.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Employee ID', 'Name', 'Regular Hours', 'Overtime Hours', 'Salary'])
        for emp_id, data in payroll.items():
            writer.writerow([emp_id, data['name'], data['regular_hours'], data['overtime_hours'], data['salary']])
    print(f"Payroll generated for {month}. Check payroll_{month}.csv")

def generate_reports():
    report_type = input("Enter report type (attendance/payroll/overtime): ")
    if report_type == 'attendance':
        with open('attendance_report.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Employee ID', 'Date', 'In Time', 'Out Time', 'Hours'])
            for emp_id, dates in attendance.items():
                for date_str, times in dates.items():
                    hours = calculate_hours(emp_id, date_str)
                    writer.writerow([emp_id, date_str, times['in'], times.get('out', ''), hours])
        print("Attendance report generated. Check attendance_report.csv")
    elif report_type == 'payroll':
        generate_payroll()  # Reuse
    elif report_type == 'overtime':
        with open('overtime_report.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Employee ID', 'Name', 'Date', 'Overtime Hours'])
            for emp_id, dates in attendance.items():
                emp_name = employees[emp_id]['name']
                for date_str, times in dates.items():
                    hours = calculate_hours(emp_id, date_str)
                    if hours > 8:
                        writer.writerow([emp_id, emp_name, date_str, hours - 8])
        print("Overtime report generated. Check overtime_report.csv")

def main():
    load_data()
    while True:
        print("\n--- Attendance & Payroll Management System ---")
        print("1. Add Employee")
        print("2. Edit Employee")
        print("3. Delete Employee")
        print("4. Sign In")
        print("5. Sign Out")
        print("6. Generate Payroll")
        print("7. Generate Reports")
        print("8. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            add_employee()
        elif choice == '2':
            edit_employee()
        elif choice == '3':
            delete_employee()
        elif choice == '4':
            sign_in()
        elif choice == '5':
            sign_out()
        elif choice == '6':
            generate_payroll()
        elif choice == '7':
            generate_reports()
        elif choice == '8':
            save_data()
            print("Data saved. Exiting.")
            break
        else:
            print("Invalid choice.")

if _name_ == "_main_":
    main()