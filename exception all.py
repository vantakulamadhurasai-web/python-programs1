try:
 n=int(input("Enter number:"))
 print(10/n)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("No error")
finaly:
    print("Always runs")
