employees = (
    "Rahul", "Priya", "Amit", "Sneha", "Rahul",
    "Riya", "Amit", "Arjun", "Priya", "Neha",
    "Karan", "Rahul", "Sneha", "Riya", "Amit",
    "Sohan", "Neha", "Priya", "Arjun", "Rahul"
)
print("Name and Frequency:")

for name in employees:
    print(name, ":", employees.count(name))
distinct_names = tuple(set(employees))

print("\nDistinct names:")
print(distinct_names)

max_frequency = 0
max_name = ""

for name in employees:
    frequency = employees.count(name)

    if frequency > max_frequency:
        max_frequency = frequency
        max_name = name

print("\nEmployee with maximum frequency:")
print(max_name)
print("Frequency:", max_frequency)

sorted_employees = tuple(sorted(employees))

print("\nAlphabetical order:")

search_name = input("\nEnter employee name: ")

if search_name in employees:
    print(search_name, "exists in the tuple")
else:
    print(search_name, "does not exist in the tuple")