age =int(input("Enter age:"))
if age<0 or age>120:
    print("Invalid age")
elif age<=4:
    print("Ticiket Prize: Free")
elif age<=12:
    print("Ticket Prize: 100")
elif age<=59:
    print("Ticket Prize: 200")
elif age>=60:
    print("Ticket Prize : 120")
    
