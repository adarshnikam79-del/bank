def bank(b,a,ch):
    if ch==1:
        return b+a
    elif ch==2 and a<=b:
        return b-a
    return "Insufficient Balance"

name=input("Name: ")
pan=input("PAN: ")
b=float(input("Balance: "))
ch=int(input("1.Deposit 2.Withdraw: "))
a=float(input("Amount: "))

print("Name:",name)
print("PAN:",pan)
print("Balance:",bank(b,a,ch))