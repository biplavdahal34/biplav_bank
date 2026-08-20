def action_type():
    while True:
        action =  input("what would you like to do?\n 1. Deposit\n 2. Withdraw\n 3. Cheak Balance\n 4. Exit\n >")
        if action not in ["1","2","3","4"]:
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
        amount =  int(input("enter the amount: "))
        if amount <= 0 :
            print("please enter a valid ammount")
            continue
        elif action == "2" and accounts[account_num]["balance"] < amount:
            print("you dont have sufficient balance")
            continue
        return amount
