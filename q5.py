withdrawamount = int(input("Enter amount:"))

balance =8000;
min_balance = 2000;

if balance - withdrawamount<=min_balance:
    balance = balance -withdrawamount
      
    print("Withdraw successfull")
    print("Remaining balance is ", balance)

else :
    print("Withdraw unsuccessful")
    print("Insufficient balance")


    

