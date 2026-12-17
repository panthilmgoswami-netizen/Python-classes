#taking the amount of money and the selling amount from the user
amount_money=float(input("Enter your amount: "))
selling_amount=float(input("Enter your selling amount: "))
if selling_amount>amount_money:
    profit=selling_amount - amount_money 
    print("It is a profit: {0}".format(profit))
else:
    print("It is a loss. ")
