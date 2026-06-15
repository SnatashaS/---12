# Домашнее задание 12

# Описание задачи:
# Разработайте простой ORM на Python. Реализуйте классы Employee (сотрудник)
# и Manager (менеджер), где Manager наследуется от Employee.

# Указания:
# 1. Реализовать базовый класс Employee с возможностью сохранения данных в словарь.
# 2. Добавить проверку данных (имя не должно быть пустым, значение зарплаты не должно быть отрицательным).
# 3. Реализовать класс Manager, который расширяет класс Employee и добавляет атрибут department и метод assign_task().
# 4. Обеспечить сохранение и загрузку данных в словарь.

# Ожидаемый результат:
# # Создание и сохранение сотрудника

# employee = Employee(1, "Иван Иванов", 50000)
# employee.save() # Сохраняется в память

# # Создание и сохранение менеджера
# manager = Manager(2, "Анна Сидорова", 80000, "IT")
# manager.save() # Сохраняется в память

# # Назначение задачи менеджеру
# manager.assign_task("Разработать новую фичу")

# # Вывод: Анна Сидорова (менеджер отдела IT) назначена задача: Разработать новую фичу

class Employee:
    def __init__(self, name: str, salary: int):
        self.name = name
        self.salary = salary

        if self.name == " ":
            raise ValueError("Имя не должно быть пустым")
        
        if self.salary < 0:
            raise ValueError("Значение зарплаты не должно быть отрицательным")
    
    def save(self):
        return {
            "name": self.name,
            "salary": self.salary
        }
    
class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def assign_task(self, task):
        print(f'Вывод: {self.name} (менеджер отдела {self.department}) назначена задача: {task}')

    def save(self):
        return {**super().save(), "department": self.department}
        
       
    

employee = Employee("Иван Иванов", 50000)
employee.save()
print(employee.save())

manager = Manager("Анна Сидорова", 80000, "IT")
print(manager.save())

manager.assign_task("Разработать новую фичу")