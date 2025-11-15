try:
    num1,num2=eval(input("Enter teo numbers , seperated by a comma: "))
    result=num1/num2
    print("The result is: ",result)

except ZeroDivisionError:
    print("Division by zero is an arithmetic error")

except SystemError:
    print("The comma is missing. Enter the numbers by seperating them like this :1,2")

except:
    print("Wrong input")

else:
    print("No exception")

finally 