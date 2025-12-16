from data_employee import load_data
from employee_management import employee_management
from attendance_tracker import attendance_tracker
from payroll_generation import payroll_generation
from reporting_generation import reporting_generation

def menu():
    
    while True:
        print("\nWelcome to Attendance & Payroll Management System - Group 1!")
        print("1. Employee Management")
        print("2. Attendance & Time Tracking")
        print("3. Payroll Generation")
        print("4. Report Generation")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            employee_management()
        
        elif choice == '2':
            attendance_tracker()
        
        elif choice == '3':
            payroll_generation()

        
        elif choice == '4':
            reporting_generation()
        
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")

load_data()
menu()