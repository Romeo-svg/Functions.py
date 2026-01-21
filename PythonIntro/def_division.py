def division(a,b):
    if b==0:
        return "Syntax Error!!!!"
    return a/b
num1=float(input("Enter First Number: "))
num2=float(input("Enter Second Number: "))
result=(division(num1,num2))
print(f"{num1} / {num2} = {result}")