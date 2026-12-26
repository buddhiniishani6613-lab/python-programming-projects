num1 = float(input("Enter First Number: ")) 
operator = input("Enter Operator (+, -, *, /): ") 
num2 = float(input("Enter Second Number: "))

if operator == "+":   
     result = num1 + num2
elif operator == "-":   
     result = num1 - num2
elif operator == "*":  
      result = num1 * num2
elif operator == "/":   55
     if num2 != 0:        
          result = num1 / num2   
     else:      
          result = "Cannot divide by zero"
else:  
      result = "Invalid Operator"

print("Result:", result)