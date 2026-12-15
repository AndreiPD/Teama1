from employee import Employee
from manager import Manager

X = 13  # Andrei-Daniel 6 + 1 + 6
Y = 7   # Predoiu

# 7 // 5 = 1 manager
# 7 // 6 = 1 task pentru fiecare manager
NUMAR_MANAGERI = Y // 5
NUMAR_TASKURI = Y // 6
NUMAR_ECHIPA = "E01"
NUME_FAMILIE_ECHIPA = ["Predoiu"]
DEPARTAMENT = NUMAR_ECHIPA + "_" + "_".join(NUME_FAMILIE_ECHIPA)

employee = Employee("Ion", 500)

manageri = []
for i in range(NUMAR_MANAGERI):
    taskuri = {}
    for j in range(NUMAR_TASKURI):
        nume_task = f"Task_{i + 1}_{j + 1}"
        taskuri[nume_task] = "New"

    manager = Manager(name="Andrei-Daniel Predoiu", salary=7000, task=taskuri, position="Team Lead", department=DEPARTAMENT)
    manageri.append(manager)

print("Obiectul din clasa Employee")
employee.display_employee()

print("\nObiectele din clasa Manager")
for manager in manageri:
    manager.display_employee()

print("\nNumarul de angajati")
print(employee.empCount)

print("\nNumarul de manageri")
print(Manager.mgr_count)

print("\nDepartamentul managerului")
for manager in manageri:
    print(manager.department)
