name= input("enter a cudtomer name:")
PAN= input("enter a pan number:")
balance= input("enter a initial account balance:")

print("deposit")
print("withdrawl")

choice=int(input("enter your choice:"))
           
if choice == 1:
    amount=(float(input("eneter your deposit amount:")))
    balance=amount + balance
elif choice == 2: 
    amount=(float(input("eneter your withdrawl amount:")))
    amount<=balance
    balance = amount - balance
else:
    print("insufficient balance:")


    print("invalid choice:")

    print("customer name:" , name)
    print("pan number:" , pan)
    print("update to balance:" , balance)
