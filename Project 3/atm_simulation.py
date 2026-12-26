balance = 10000

print("===== ATM SYSTEM =====") 
print("1. Check Balance") 
print("2. Deposit Money") 
print("3. Withdraw Money") 
print("4. Exit")

choice = int(input("Enter your choice: "))

if choice == 1:  
    print("Balance:", balance)
elif choice == 2: 
    deposit = int(input("Enter Deposit Amount: "))  
    balance = balance + deposit   
    print("New Balance:", balance)

elif choice == 3:    
    withdraw = int(input("Enter Withdraw Amount: "))

    if withdraw <= balance:        
        balance = balance - withdraw        
        print("New Balance:", balance)   
    else:     
       print("Insufficient Balance")

elif choice == 4: 
       print("Thank you for using ATM!")

else:   
       print("Invalid Choice")