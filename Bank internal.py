from datetime import datetime
class Bank:
    def __init__(self,bank_name):
        self.accounts = {}
        self.transcation = []

    # create a new customer account
    def create_account(self,acc_no,name,balance=0):
        if acc_no in self.accounts:
            print("Account already exists!")
            return
        if balance < 0:
            print("Initial balance cannot be negative!")
            return
        self.accounts[aacc_no] ={
            "name"=name,
            "balance"=balance
            }
        print("Account created successfully!")
        self.add_transcation(
            acc_no,"Account balance",balaance
            )
        #Display account detials
        def display_account(self,acc_no):
            if acc_no not in self.accounts:
                print("Account not found!")
                return
            
            account = self.accounts[acc_no]

            print("\nAccount Detials")
            print("---------------------")
            print("Bank name:", self.bank_name)
            print("Account number:",acc_no)
            print("Customer name:", account["name"])
            print("Balance: Rs.",account["balance"])

          #main program
            bank =Bank("

                       print("\n==========BANK MANAGEMENT SYSTEM==========")
                       print("1.Create Account")
                       print("2.Check Balance")
                       print("3.display amount")
                       print("4.Exit")
                       choice=input("Enter your choice")
                       if choice==1
                       acc_no=input("
                      
