employees = {}

n = int(input("Enter number of employees: "))

for i in range(n):
    name = input("Enter employee name: ")
    badge = int(input("Enter badge ID: "))
    employees[name] = badge

search_id = int(input("Enter badge ID to search: "))

found = False

for name, badge in employees.items():
    if badge == search_id:
        print("Owner:", name)
        found = True
        break

if not found:
    print("ID not found")
