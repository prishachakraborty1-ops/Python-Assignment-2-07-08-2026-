employee = {
    "E1": {
        "emp_name": "Rahul",
        "designation": "Manager",
        "department": "HR",
        "salary": 50000
    },

    "E2": {
        "emp_name": "Priya",
        "designation": "Developer",
        "department": "IT",
        "salary": 60000
    },

    "E3": {
        "emp_name": "Amit",
        "designation": "Tester",
        "department": "IT",
        "salary": 45000
    },

    "E4": {
        "emp_name": "Sneha",
        "designation": "Analyst",
        "department": "Finance",
        "salary": 55000
    },

    "E5": {
        "emp_name": "Riya",
        "designation": "Developer",
        "department": "IT",
        "salary": 70000
    }
}
print("Employee E1:")
print(employee["E1"])
print("Department of E4:",
      employee["E4"]["department"])
max_salary = 0
max_employee = ""

for emp_id in employee:
    salary = employee[emp_id]["salary"]

    if salary > max_salary:
        max_salary = salary
        max_employee = emp_id

print("Employee with maximum salary:")
print(employee[max_employee])
employee["E6"] = {
    "emp_name": "Arjun",
    "designation": "Developer",
    "department": "IT",
    "salary": 65000
}

print("After adding new employee:")
print(employee)