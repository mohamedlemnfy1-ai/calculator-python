#input first number 
num1 = float(input('Enter Frist number :'))
#input the operator
operator = input("Enter Operator :")
#input second number
num2 = float(input('Enter Second number :'))
#if 
if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "/":
    print(num1 / num2)
elif operator == "*":
    print(num1 * num2)
else : 
    print("Invalid operator , no result")
