import os
import Employee

# Global Variables
DAILY_HOURS1 = 13 # Mon-Thr & Sun
DAILY_SCHEDULE = [
    [ 'Hot-Line', 'Cold-Line', 'Cashier'],
    [ 'Open', 'Open', 'Open'],
    [ 'Close', 'Close', 'Close'],
]

def clear_page(): # Temporary method, emulates a clear page by calling print() 100 times
    for i in range(100):
        print()

def count_number_of_files(directory_path):
    try:
        count = []
        files = os.listdir(directory_path)
        for file in files:
            file_path = os.path.join(directory_path, file)
            if file.endswith('.txt') and os.path.isfile(file_path):
                count.append(file)
        return count

    except FileNotFoundError:
        print('No such file or directory')
        return -1
    except Exception as e:
        print(f"An error occurred: {e}")
        return -1

def availability_check():
    employees = count_number_of_files(os.getcwd())
    employee_count = len(employees)
    for employee in range(employee_count):
        with open(employees[employee], 'r') as item:
            name = item.readline().split(" ", 1)[1]
            name = name.split('\n')[0]
            item.readline()
            availability = item.readline().split(" ", 2)[2]
            availability = availability.split('\n')[0]
        item.close()
        print(f"{name}, \n{availability}\n")

def weekly_hours_left(employee_name): # Returns the number of schedulable hours for employee
    employee_file = os.path.join(os.getcwd(), employee_name.replace(' ', '').lower() + '.txt')
    with open(employee_file, 'r') as current_file:
        hours_left = current_file.readlines()
        hours_left = hours_left[len(hours_left) - 1]
        hours_left = hours_left.split(':', 1)[1].strip().replace('\n', '')
    current_file.close()
    return hours_left

def main():
    action = int(input("What would you like to do?\n"
                       "(1) Create Employee\n"
                       "(2) Check Employee Availability\n"
                       "(3) Check Employee Weekly Hours Left\n"
                       "(4) Exit\n"
                       "-> "))
    match action:
        case 1:
            while True:
                name = input("What is the employee name? ")
                position = input("What is the employee position(s)? ")
                work_days = input("What is the employee work days? ")
                employment = input("What is employment status? ")
                employee = Employee.Employee(name, position, work_days, employment)
                employee.create_employee()
                ask_continue = input("Would you like to continue? (Y/N): ")
                if ask_continue.strip().upper() != 'Y':
                    print('Goodbye')
                    exit()
        case 2:
            print(f"Employee files: {count_number_of_files(os.getcwd())}\n")
            availability_check()
        case 3:
            person = input("Enter employee name: ")
            print(f"{person} has {weekly_hours_left(person)} hours left")
        case _:
            print("Goodbye")

if __name__ == '__main__':
    main()