class Employee:
    """Clasa de baza pentru toti angajatii."""

    empCount = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.empCount += 1

    def display_emp_count(self):
        print(f"Numarul total de angajati este {Employee.empCount}")

    def display_employee(self):
        print(f"Nume: {self.name}, Salariu: {self.salary}")

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}:")
        for task_name, task_status in self.tasks.items():
            if task_status == status:
                print(task_name)
