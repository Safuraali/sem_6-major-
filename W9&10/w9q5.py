Dept_A = {}
Dept_B = {}
Dept_C = {}

n1 = int(input("Enter number of items in Dept_A: "))
for i in range(n1):
    key = input("Enter key: ")
    value = input("Enter value: ")
    Dept_A[key] = value

n2 = int(input("Enter number of items in Dept_B: "))
for i in range(n2):
    key = input("Enter key: ")
    value = input("Enter value: ")
    Dept_B[key] = value

n3 = int(input("Enter number of items in Dept_C: "))
for i in range(n3):
    key = input("Enter key: ")
    value = input("Enter value: ")
    Dept_C[key] = value
Patient_Profile=Dept_A | Dept_B |Dept_C
#Patient_Profile = {**Dept_A, **Dept_B, **Dept_C}

print("Complete Patient Profile:")
print(Patient_Profile)
