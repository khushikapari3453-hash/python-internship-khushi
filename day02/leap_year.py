#જો વર્ષ 400 થી divide થાય તો Leap Year.
#નહિતર જો વર્ષ 100 થી divide થાય તો Normal Year.
#નહિતર જો વર્ષ 4 થી divide થાય તો Leap Year.
#બાકી Normal Year.

year=int(input("enter year:"))

if(year%400==0):
    print("leap year.")
elif(year%100==0):
    print("normal year.")
elif(year%4==0):
    print("leap year.")
else:
    print("normal year.")