days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
month = int(input("Enter month (1-12): "))
year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    days[1] = 29  

if 1 <= month and month <= 12:
    print("Number of days:", days[month - 1])
else:
    print("Invalid month")
