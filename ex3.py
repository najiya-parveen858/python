# balance=8000
# withdraw=int(input("amount for withdrawing: "))
# remaining_balance=balance-withdraw
# print("remaining balance after withdrawing {withdraw}is ;{remaining_balance}")


# class insufficientBalanceError(Exception):
#     pass
# balance=8000
# withdraw=int(input("amount for withdrawing: "))
# if balance<withdraw:
#     raise insufficientBalanceError("given withdraw amount is more than balance")
# remaining_balance=balance-withdraw
# print(f"remaining balance after withdrwaing{withdraw} is ;{remaining_balance}")

# class insufficientBalanceError(Exception):
#     def __init__(self,withd,bal):
#         self.withdraw=withd
#         self.balance=bal
#         super().__init__(f"cannot withdraw{self.withdraw},balance is only {self.balance}")
# balance=8000
# withdraw=int(input("amount for withdrawing: "))

# # if balance<withdraw:
# #     raise insufficientBalanceError

# if balance<withdraw:
#     # raise insufficientBalanceError("given withdraw amount is more than balance")
#     raise insufficientBalanceError(withdraw,balance)
# remaining_balance=balance-withdraw
# print(f"remaining balance after withdrwaing{withdraw} is ;{remaining_balance}")


class insufficientBalanceError(Exception):
    def __init__(self,withd,bal):
        self.withdraw=withd
        self.balance=bal
        super().__init__(f"cannot withdraw{self.withdraw},balance is only {self.balance}")
balance=8000
try:
    balance=8000
    withdraw=int(input("amount for withdrawing: "))
    if balance<withdraw:
        raise insufficientBalanceError(withdraw,balance)
    remaining_balance=balance-withdraw
    print(f"remaining balance after withdrwaing{withdraw} is ;{remaining_balance}")

except Exception as e:
    print(e)
    print(e.balance)
    print(e.withdraw)


