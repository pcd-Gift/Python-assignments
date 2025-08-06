num1 =float(input("enter first number="))
num2 =float(input("enter first number="))
mathoperation =input("enter operation (-, +, *, /):")

if mathoperation =="-":
   difference = num1 - num2
   print(f"difference:{difference}")

elif mathoperation == "+":
     Addition = num1 + num2
     print(f"addition:{Addition}")

elif mathoperation == "*":
    product = num1 * num2
    print(f"Product:{product}")

elif mathoperation == "/":
 division = num1 / num2
 print(f"Division:{division}")
else:
 print("error")








