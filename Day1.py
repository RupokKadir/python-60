# "Hi" + "There"
# "Hi" * 3
# "Hi" + 3

#ANSWER:

"Hi" + 3

#Question: What are the values of a and b after these lines run?

#ANSWER:

a = 10
b = a
a = a + 5

#Question: Write a short program that asks for a bill amount, then prints the total with a 13% HST added. For an input of 100, it should print something like Total: 113.0
inputAmount = float(input("What is the bill amount?"))
nextAmount = 0.13 * inputAmount
finalAmount = inputAmount + nextAmount
print(finalAmount)







