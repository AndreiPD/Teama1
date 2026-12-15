from employee import Employee


class Manager(Employee):

    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department

        if isinstance(task, dict):
            self.tasks.update(task)
        else:
            self.modify_task(str(task), "New")

        Manager.mgr_count += 1

    def display_employee(self):
        # X = 13  Andrei-Daniel 13 % 6 = 1.
        # Pentru cazul 1
        print(f"Nume: {self.name}")
