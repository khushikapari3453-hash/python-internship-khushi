def sum_of_digit(num):
    total=0

    while num>0:
        digit=num%10
        total=total+digit
        num=num//10

    return total
num=int(input("enter number:"))
print("sum of total is:",sum_of_digit(num))