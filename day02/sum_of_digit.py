num = int(input("Enter a number: "))

total = 0

while num > 0:
    digit = num % 10 # % last number fund kare
    total = total + digit # last number add thai
    num = num // 10 # last number dur thai

print("Sum of digits:", total)