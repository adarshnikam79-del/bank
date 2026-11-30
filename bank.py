def bank(b, a, ch):
    if ch == 1:
        return b + a
    elif ch == 2 and a <= b:
        return b - a
    return "Insufficient Balance"

name = "Adarsh"
pan = "ABCDE1234F"
b = 5000
ch = 1
a = 1000

print("Name:", name)
print("PAN:", pan)
print("Balance:", bank(b, a, ch))