#Number 3 થી divide થાય તો Fizz print કરો.
#Number 5 થી divide થાય તો Buzz print કરો.
#Number 3 અને 5 બંનેથી divide થાય તો FizzBuzz print કરો.
#બાકી હોય તો Number print કરો.

num=int(input("enter any number:"))

if(num<0):
    print("number is not velid.")
elif(num%3==0 and num%5==0):
    print("number is FizzBuzz")
elif(num%5==0):
    print("number is Buzz")
elif(num%3==0):
    print("number is Fizz")
else:
    print(num)