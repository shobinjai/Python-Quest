current_balance=10000
while True:
    print("")
    print("Welcome to ATM")
    print("Check balance = Press 1")
    print("Deposit = Press 2")
    print("Withdraw = Press 3")
    print("Exit = Press 4")
    a=int(input("Enter your service:"))
    if a==1:
        print("Your Balance is:",current_balance)
        print("Thank you") 
    elif a==2:
        amount=int(input("Enter amount to deposit:"))
        current_balance = current_balance+amount
        print("Updated Balance is:",current_balance)
        print("Thank you") 
    elif a==3:
        amount=int(input("Enter amount to withdraw:"))
        current_balance = current_balance-amount
        if amount<=current_balance:
            print("Remaining Balance is:",current_balance)
        else:
            print("Insufficient balance")
        print("Thank you") 
    elif a==4:
        print("Thank you")  
        break
    else:
        print("Invalid input")     
        
