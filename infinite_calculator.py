#Smart Calculator
def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a , b) :
    return a * b

def divide(a , b):
    if b == 0:
        return "Cannot be divided by zero."
    return a / b

print("MY INFINITE CALCULATOR")
#Calculator using while loop
while True:
    
    print("\n_ _ _SELECT_OPERATIONS:-       ")
    operations = ('1.add','2.substract','3.multiply','4.divide','5.exit')
    for op in operations:
      print(f"-",op.title())

#Choosing operations 
    choice = input("Choose an option (1-5) to perform operation:" )  

#To exit the loop
    if choice == "5":
       print('Calculator closed')
       break
#handling wrong input
    if choice not in ["1","2","3","4"]:
        print("Invalid Choice please enter numbers within 1-5")
        continue 
    
    
#Taking Input numbers
    try:     
        num1 = float(input("Enter first number: "))        
        num2 = float(input("Enter second number:"))
    except  ValueError:
        print(" Please enter valid numbers:") 
        continue 
#Performing operations 
    if choice == "1":
        result = add(num1,num2) 
        print(f"Result =",result) 
    elif choice == "2":
        result = subtract(num1,num2)
        print(result)
     
    elif choice == "3":
         result = multiply(num1,num2)
         print(result)
    elif choice == "4":
         result = divide(num1,num2)
         print(result)
    else:
         print("INVALID INPUT ! Please try again ")
         
         
     

        
    




 
 
        
   
 