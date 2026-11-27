def double(n):
    print(n * 2)

x = double(5)
print(x)

# prints 10, then null

def tips(bill):
    return bill * 0.15, bill * 0.20

low, high = tips(50)
print(high)

# prints 10.0

def cad_to_usd(cad, rate=0.71):
    return cad * rate

cad_to_usd(100)
cad_to_usd(100, 0.75)

# first call will return cad, which is 71.0, and the 2nd one will return 75.0

def add_hst(amount):
    total = amount * 1.13
    print(total)

total = add_hst(100)
print("Total:", total)

# Error is I think you have to replace the first print statement with return total

def discount(price, percent=10):
    return price - price * percent / 100

discount(50)
discount(50, 20)

#prettu sure the default function template is: function(x, y) and basically you called function(x) for the first recall and then the function(x, y) on the next one.

#first return:
#50 - 50 x 10/100
#= 50 - 50 x 0.1
#= 50 - 5
#= 45

#2nd return:
#50 - 50 x 20/100
#= 50 - 50 x 0.2
#= 50 - 10
#= 40
#∴ first return is 45 and 2nd return is 40

def split_bill(total, people=2):
    share = total / people
    tip = (total * 0.15) + total
    return share, tip


each_share, new_tip = split_bill(120, 4)
print("Your share and tip is" + split_bill)