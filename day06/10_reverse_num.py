def rev_num(num):
    reverse=0

    while num>0:
        digit=num%10
        reverse=reverse*10+digit
        num=num//10

    return reverse

num=int(input("enter any number:"))
print("reverse numbwr is:",rev_num(num))