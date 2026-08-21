import sys

def action_type():
    while True:
        action =  input("what would you like to do?\n 1. Deposit\n2. Withdraw\n3. Cheak Balance\n4. Transfer\n5. Exit\n >")
        if action not in ["1","2","3","4","5"]:
            print ("select a valid number")
        return action

def account_number(accounts):
    while True:
        account_no = input("Account number:")
        if account_no not in accounts:
            print ("enter a valid account number")
            continue
        return account_no
        
def _amount(accounts,account_num,action):
    while True:
        amount =  int(input("Enter amount: "))

        if amount <= 0 :
            print("Enter valid ammount")
        elif action == "2" and accounts[account_num]["balance"] < amount:
            print("You dont have sufficient balance")
            action_1 = input("Would you like to try again? (y/n)?").strip().lower()
            if action_1 in ("y", "yes"):
                continue
            print("Tranaction cancelled\nReason: INSUFFICENT BALANCE")
            sys.exit()
        return amount

def transfer_func(accounts,account_num):
    while True:
        trans_accnum = input("Transfer Account Number:")
        if trans_accnum not in accounts:
            print("Account Number Dosent Exist")
            user_input = input("Would you like to try again? (y/n)?")
            if user_input in ("y", "yes"):
                continue
            print("Tranaction cancelled\nReason: User Input")
            sys.exit()           


        amount = int(input("Enter Amount: "))
        if amount <= 0:
            print("Enter Valid Amount")
        elif accounts[account_num]["balance"] < amount:
            print("Insufficient Balance")
            user_input = input("Would you like to try again? (y/n)?")
            if user_input in ("y", "yes"):
                continue
            print("Tranaction cancelled\nReason: User Input")
            sys.exit()
        return trans_accnum,amount
            
