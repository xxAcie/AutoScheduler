import Main

class Employee: # Main Class for employee. Sets important employee variables
    def __init__(self, name, position, work_days, employment):
        self.name = name
        self.position = position
        self.work_days = work_days
        self.employment = employment
        self.max_hours = len(work_days.replace(" ", "").split(",")) * 8

    def create_employee(self): # Used for creating employees. Each employee receives a txt file containing their information.
        try:
            with open(f"{self.name.lower().replace(" ", "")}.txt", 'x') as employee: # 'x' for exclusive, will not generate/replace an already existing file
                employee.write(f"Name: {self.name}\n")
                employee.write(f"Position: {self.position}\n")
                employee.write(f"Work Days: {self.work_days}\n")
                employee.write(f"Employment: {self.employment}\n")
                employee.write(f"Max Hours (per week): {self.max_hours}\n")
                employee.close()
        except FileExistsError:
            Main.clear_page()
            print("File already exists!")