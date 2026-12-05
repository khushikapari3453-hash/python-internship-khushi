num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10 # last number find kare
    reverse = reverse * 10 + digit 
    num = num // 10 #last number dur kare

print("Reverse number:", reverse)