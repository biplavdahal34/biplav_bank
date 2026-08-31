import json
from bank.inputfunc import account_number, _amount, action_type, transfer_func
import sys


with open("accounts.json") as file:
    accounts = json.load(file)
      






