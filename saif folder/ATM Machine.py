#1.check balance
#2.deposit
#3.Withdraw
#4.exit
#enter your choice:
balance=1000
def show_menu():
        print("Welcome To Saif's ATM Machine")
        print()
        print("1.check balance")
        print("2.deposit")
        print("3.Withdraw")
        print("4.exit")
        print()
        
def get_choice():
    while True:
        try:
            choice=int(input("Enter Your choice:"))
            return choice
        except ValueError:
            print("invalid Input,Please Enter a Number")
            
            
def deposit(balance):
    while True:
        
            try:
                n=int(input("enter The Amount That you want to deposit:"))
                if n<=0:
                    print("Invalid Deposit")
                    continue
            except ValueError:
                print("invalid Input,Please Enter a Valid Amount")
                continue
            balance+=n
            print("balance now is",balance)
            print("Amount Deposited Successfully!")
            return balance
            break
        
def withdraw(balance):
    while True:
        try:
            m=int(input(("Enter the amount that You Want to withdraw:")))
            if m<=0:
                print("Invalid Withdrawal")
                continue
        
        except ValueError:
            print("invalid Input,Please Enter a Valid Amount")
            continue
        if m>balance:
            print("Insufficient Bank Balance!Try Again")
            continue
        balance-=m
        print("Withdrawal Successful")
        print("balance now is",balance)
        return balance
        break
        
    

while True:
    show_menu()
    choice=get_choice()
    if choice==1:
        print("Your Current Balance is:",balance)
    elif choice==2:
        balance=deposit(balance)
    elif choice==3:
        balance=withdraw(balance)
    elif choice==4:
        print("Thank you for using saif's atm")
        break
    else:
        print("Invalid value Entered Try Again")