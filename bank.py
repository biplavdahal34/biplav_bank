import json
from inputfunc import account_number, _amount, action_type
import sys


with open("accounts.json") as file:
    accounts = json.load(file)

class Accounts:
    def __init__(self, amount, account_num):
        self.amount = amount
        self.account_num = account_num

    def withdraw(self):

        if accounts[self.account_num]["balance"] < self.amount:
            print("You dont have sufficient funds.\n Please try again")
            return  
        accounts[self.account_num]["balance"]-= self.amount
        with open("accounts.json","w")as file:
            json.dump(accounts, file, indent = 2)

    def deposit(self):
        accounts[self.account_num]["balance"] += self.amount
        with open("accounts.json","w")as file:
            json.dump(accounts, file, indent = 2)

def main():
    account_num = account_number(accounts)
    action = action_type()

    if action == "4":
        sys.exit()
    if action == "3":
        print("Your balance is",accounts[account_num]["balance"])

    else:
        amount = _amount(accounts,account_num,action)
        account = Accounts(amount,account_num)
        if action == "1":
            account.deposit()
        elif action == "2" :
            account.withdraw()
        if input("Do you want a recipet? (y/n)").strip().lower() == "y":
            with open("accounts.json")as file:
                print("Your current balance is ",accounts[account_num]["balance"])


print("thank you for choosing our bank")




if __name__ == "__main__":
    main()