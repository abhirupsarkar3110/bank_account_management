from src.banking import bankAccountSBI

print("Press:\n1 for creating your bank account\n2 for setting your password\n3 for depsoting money to your account\n4 for checking balance\n5 for withdrawing money\n6 for viewing transaction history\n7 for logging out")
bankAcc=bankAccountSBI()
choice=int(input("Enter a number from 1 to 7:"))
while choice!=7:
    if choice==1:
        bankAcc.createAcc()
    elif choice==2:
        while True:
            count_strongPass=bankAcc.createStrongPass()
            if count_strongPass:
                break
    elif choice==3:
        bankAcc.deposit()
    elif choice==4:
        bankAcc.showBalance()
    elif choice==5:
        bankAcc.withdraw()
    elif choice==6:
        for i in bankAcc.transaction():
            print(i)
    choice=int(input("Enter your choice:"))

print("You have been logged out successfully!")