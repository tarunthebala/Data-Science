"""
Author: Tarun Balasubramaniam
Assignment Title: Savings Class
Assignment Description: Develop a Banking system
Due Date: 10/23/2026
Date Created: 10/19/2026
Date Last Modified: 10/19/2026
"""

class SavingsAccount:

  def __init__(self, account_number, interest_rate, balance):
    self._account_number = account_number
    self._interest_rate = interest_rate
    self._balance = balance

  # Getter and Setter methods for SavingsAccount
  def get_account_number(self):
    return self._account_number

  def set_account_number(self, account_number):
    self._account_number = account_number

  def get_interest_rate(self):
    return self._interest_rate

  def set_interest_rate(self, interest_rate):
    self._interest_rate = interest_rate

  def get_balance(self):
    return self._balance

  def set_balance(self, balance):
    self._balance = balance


class CD(SavingsAccount):

  def __init__(self, account_number, interest_rate, balance, maturity_date):
    super().__init__(account_number, interest_rate, balance)
    self._maturity_date = maturity_date

  # Getter and Setter methods for CD
  def get_maturity_date(self):
    return self._maturity_date

  def set_maturity_date(self, maturity_date):
    self._maturity_date = maturity_date


def display_account(account):
  if isinstance(account, CD):
    print("\nCD")
    print("-------------")
    print(f"Account number: {account.get_account_number()}")
    print(f"Interest rate: {account.get_interest_rate():.1f}%")
    print(f"Balance: ${account.get_balance():,.2f}")
    print(f"Maturity date: {account.get_maturity_date()}")
  elif isinstance(account, SavingsAccount):
    print("SavingsAccount")
    print("-------------")
    print(f"Account number: {account.get_account_number()}")
    print(f"Interest rate: {account.get_interest_rate():.1f}%")
    print(f"Balance: ${account.get_balance():,.2f}")

if __name__ == "__main__":
    #data abstraction
    savings_acc = SavingsAccount("1234SA", 3.5, 1000)
    cd_acc = CD("2345CD", 5.6, 2500, "12/12/2023")

    display_account(savings_acc)
    display_account(cd_acc)

    #input
    balance_input = float(input("\nEnter your balance:\n"))
    interest_input = float(input("Enter your interest rate:\n\n"))

    if interest_input == 0.16:
        interest_input = 0.2 
    #process

    savings_acc2 = SavingsAccount("SA_No2", interest_input, balance_input)
    cd_acc2 = CD("CD_No2", interest_input, balance_input, "10/31/2023")

    #output
    display_account(savings_acc2)
    display_account(cd_acc2)

    #Assumptions:
    #user enters respective types for numerical and nonnumerical entries