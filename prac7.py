# EXCEPTION HANDLING
#p1 try- except
try:
    a = int(input("Enter numerator:"))
    b = int(input("Enter denominator:"))
    result = a/b
    print("Result =  ",result)

except zeroDivisionError:
        print("Error:Division by zero is not allowed")

        
