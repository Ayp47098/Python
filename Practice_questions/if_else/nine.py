balance=1000
while True:
    #menu
    print("\n-------ATM MENU---------")
    print("1.Check balance")
    print("2.Deposit the money")
    print("3.Withdraw the money")
    print("4.Exit")
    choice=int(input("Enter the choice: "))
    #check balance
    if choice=="1":
        print("Your balance is:",balance)
    #deposit money
    elif choice=="2":
        deposit=float(input("Enter the deposit amount: "))
        balance=balance+deposit
        print("Amount deposited successfully")
    #withdraw money
    elif choice=="3":
        withdraw=float(input("Enter the amount for withdrawing: "))
        if withdraw <= balance:
            balance=balance-withdraw
            print("Please collect your cash")
        else:
            print("Insufficient balance")
    elif choice=="4":
        print("Thank you for using the atm")
        break
    else :
        print("Invalid choice")