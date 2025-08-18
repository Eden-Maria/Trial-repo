num1=float(input("Enter first number:"))
operand=input ("Enter operand(+,-,*,/): ")
num2=float(input("Enter second number: "))

if operand == "+":
   result= num1+num2
   print(result)
elif operand== "-":
     result=num1-num2
     print(result)
elif operand == "*":
     result=num1*num2
     print(result)
elif operand=="/":
     result= num1/num2
     print (result)
else :
     print ('Invalid operation  please enter(+,-,/,*)')
   
print(result)