#Profit loss

actualCost = float(input(" Please Enter the Actual Price: "))
saleAmount = float(input(" Please Enter the Sales Amount: "))
 
if (saleAmount > actualCost):
    amount = saleAmount - actualCost
    print("Total Profit = ", amount)
else:
    print("No Profit!!!")