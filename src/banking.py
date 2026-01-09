class bankAccountSBI:
    def __init__(self,balance=0,arr_deposition=[],arr_withdrawal=[],arr_transactionHistory=[]):
        self.balance=balance
        self.depositionHistory=arr_deposition
        self.withdrawHistory=arr_withdrawal
        self.transactionHistory=arr_transactionHistory
    # Acc credentials
    def createAcc(self):
        self.name=input("Enter your name:")
        self.age=int(input("Enter your age:"))
        self.dob=input("Enter your date of birth as DD-MM-YYYY:")
        if self.age<=18:
            print("you are not eligible for creating a bank account")
        else:
            print(f"Your account has been successfully created\nUsername: {self.name.lower().replace(" ","_")}")
    
    # Creating a strong password
    def createStrongPass(self):
        count_specialChar=0
        count_number=0
        self.passwd=input("Enter a password:")
        for chr in self.passwd:
            if chr.isalnum():
                count_specialChar+=1
            if chr.isnumeric():
                count_number+=1
        if count_number!=0 and count_specialChar!=0:
            print("Password accepted successfully!")
            return 1
        else:
            print("Try a stonger one!")
            return 0
    def deposit(self):
        self.deposit_amount=float(input("Enter the amount you want to deposit:"))
        if self.deposit_amount<=0:
            print("Amount cannot be zero or negative")
        else:
            self.balance+=self.deposit_amount
            self.transactionHistory.append(f"{self.deposit_amount}$ was deposited")
            self.depositionHistory.append(f"{self.deposit_amount}$ was deposited")
            print(f"{self.deposit_amount}$ have been deposited in your account")


    def showBalance(self):
        print(f"Your current balance is {self.balance}$")

        
    def withdraw(self):
        self.withdraw_amount=float(input("Enter the amount you want to withdraw:"))
        if self.withdraw_amount<0:
            print("Withdraw amount cannot be negative!")
        elif self.withdraw_amount>=self.balance:
            print("Cannot withdraw more than the present balance.")
        else:
            self.balance-=self.withdraw_amount
            self.transactionHistory.append(f"{self.withdraw_amount}$ was withdrawn")
            self.depositionHistory.append(f"{self.withdraw_amount}$ was withdrawn")
            print(f"{self.withdraw_amount}$ have been withdrawn from your account ")

        
    def transaction(self):
        print("Press:\nD for deposition history\nW for withdrawal history\nT for transaction history")
        ch=input("Enter your choice")
        if ch=="D":
            return self.depositionHistory
        elif ch=="W":
            return self.withdrawHistory
        elif ch=="T":
            return self.transactionHistory
        else:
            return 0 
        